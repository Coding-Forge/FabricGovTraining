"""Focused offline checks. Run with unittest discovery from the repository root."""

from datetime import timedelta
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from event_quality import classify_lines
from telemetry_producer import BASE_TIME, generate_events, utc_text, write_jsonl


ROOT = Path(__file__).resolve().parent


def classify(events, **kwargs):
    return classify_lines((json.dumps(event) for event in events), **kwargs)


class OfflineExampleTests(unittest.TestCase):
    def test_default_faults_reconcile_and_preserve_evidence(self):
        accepted, rejected, summary = classify(generate_events())
        self.assertEqual(
            (summary["raw_records"], summary["accepted_records"], summary["rejected_records"]),
            (60, 48, 12),
        )
        self.assertEqual(summary["rejection_reasons"], {
            "duplicate_event_id": 3, "missing_device_id": 3,
            "invalid_measurement": 3, "unsupported_schema": 3,
        })
        self.assertEqual(summary["late_accepted_records"], 3)
        self.assertEqual(summary["out_of_order_accepted_records"], 6)
        self.assertEqual(summary["outside_operating_range_records"], 14)
        self.assertEqual(len({row["event_id"] for row in accepted}), 48)
        self.assertEqual(
            sorted(row["source_line"] for row in accepted + rejected), list(range(1, 61))
        )
        self.assertEqual(json.loads(rejected[0]["raw_line"]), next(generate_events()))

    def test_baseline_metrics_and_comparison_window(self):
        accepted, _, _ = classify(generate_events())
        for device, outside, last_id in (
            ("DEVICE-01", 5, "S05-SEED5-000019"),
            ("DEVICE-02", 5, "S05-SEED5-000039"),
            ("DEVICE-03", 4, "S05-SEED5-000059"),
        ):
            rows = [row for row in accepted if row["device_id"] == device]
            self.assertEqual(len(rows), 16)
            self.assertEqual(sum(row["latency_seconds"] for row in rows), 222)
            self.assertEqual(sum(row["outside_operating_range"] for row in rows), outside)
            self.assertEqual(max(rows, key=lambda row: (
                row["event_time_utc"], row["event_id"]
            ))["event_id"], last_id)
        full_window = [row for row in accepted if
                       "2026-11-30T23:57:00Z" <= row["event_time_utc"] <
                       "2026-12-01T00:01:00Z" and
                       row["ingest_time_utc"] <= "2026-12-01T00:02:00Z"]
        midnight_window = [row for row in full_window if
                           row["event_time_utc"] >= "2026-12-01T00:00:00Z"]
        self.assertEqual((len(full_window), len(midnight_window)), (48, 44))
        self.assertEqual(
            [row["source_line"] for row in full_window if row not in midnight_window],
            [5, 6, 25, 45],
        )

    def test_seed_and_pacing_do_not_change_payload(self):
        unpaced, paced = io.StringIO(), io.StringIO()
        write_jsonl(generate_events(3), unpaced)
        write_jsonl(generate_events(3), paced, rate=1000)
        self.assertEqual(unpaced.getvalue(), paced.getvalue())
        self.assertNotEqual(list(generate_events(seed=5)), list(generate_events(seed=6)))

    def test_fault_switches_and_partial_cycle(self):
        _, rejected, summary = classify(generate_events(23, faults=()))
        self.assertEqual(rejected, [])
        self.assertEqual(summary["accepted_records"], 23)
        self.assertEqual(summary["late_accepted_records"], 0)
        self.assertEqual(summary["out_of_order_accepted_records"], 0)
        for fault, reason in (
            ("duplicate", "duplicate_event_id"), ("missing_device", "missing_device_id"),
            ("measurement", "invalid_measurement"), ("schema", "unsupported_schema"),
        ):
            with self.subTest(fault=fault):
                _, _, summary = classify(generate_events(20, faults=(fault,)))
                self.assertEqual(summary["rejection_reasons"], {reason: 1})

    def test_invalid_records_have_one_primary_reason_and_do_not_claim_identity(self):
        event = next(generate_events(faults=()))
        bad = dict(event, device_id="", temperature_c="bad")
        accepted, rejected, summary = classify_lines([
            "", "{bad", "[]", json.dumps(bad), json.dumps(event), json.dumps(event),
        ])
        self.assertEqual(len(accepted), 1)
        self.assertEqual([row["reason"] for row in rejected], [
            "invalid_json", "invalid_json", "invalid_object",
            "missing_device_id", "duplicate_event_id",
        ])
        self.assertEqual(summary["raw_records"], 6)

    def test_timestamp_measurement_schema_and_normalized_identity_boundaries(self):
        base = next(generate_events(faults=()))
        for field, value, reason in (
            ("schema_version", True, "unsupported_schema"),
            ("event_time_utc", "2026-12-01T00:00:00", "invalid_timestamp"),
            ("event_time_utc", "2026-02-30T00:00:00Z", "invalid_timestamp"),
            ("event_time_utc", "2026-12-01T00:00:03Z", "future_event_time"),
            ("temperature_c", "NaN", "invalid_measurement"),
            ("temperature_c", float("inf"), "invalid_measurement"),
            ("temperature_c", True, "invalid_measurement"),
            ("temperature_c", 101, "invalid_measurement"),
            ("status_code", "UNKNOWN", "invalid_status"),
        ):
            with self.subTest(field=field, value=value):
                _, rejected, _ = classify([dict(base, **{field: value})])
                self.assertEqual(rejected[0]["reason"], reason)
        changed = dict(base, event_id=" " + base["event_id"].upper() + " ")
        _, rejected, _ = classify([base, changed])
        self.assertEqual(rejected[0]["reason"], "duplicate_event_id")

    def test_lateness_boundary_and_out_of_order_are_annotations(self):
        events = list(generate_events(3, faults=()))
        for index, seconds in enumerate((120, 121, 2)):
            events[index]["ingest_time_utc"] = utc_text(
                BASE_TIME + timedelta(seconds=index + seconds)
            )
        events[2]["event_time_utc"] = utc_text(BASE_TIME)
        accepted, rejected, summary = classify(events)
        self.assertEqual(rejected, [])
        self.assertEqual([row["is_late"] for row in accepted], [False, True, False])
        self.assertEqual(summary["out_of_order_accepted_records"], 1)

    def test_cli_rehearsal_and_existing_output_protection(self):
        with tempfile.TemporaryDirectory(prefix="s05-test-") as folder:
            raw = Path(folder) / "raw.jsonl"
            output = Path(folder) / "quality"
            producer = [sys.executable, str(ROOT / "telemetry_producer.py"),
                        "--output", str(raw)]
            quality = [sys.executable, str(ROOT / "event_quality.py"),
                       "--input", str(raw), "--output-dir", str(output)]
            subprocess.run(producer, check=True, capture_output=True, text=True)
            subprocess.run(quality, check=True, capture_output=True, text=True)
            summary = json.loads((output / "summary.json").read_text())
            self.assertEqual(summary["accepted_records"], 48)
            for command in (producer, quality):
                self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
            self.assertEqual(len(raw.read_text().splitlines()), 60)
            self.assertEqual(len((output / "accepted.jsonl").read_text().splitlines()), 48)

    def test_invalid_configuration_does_not_create_output(self):
        for count in (0, 100_001):
            with self.assertRaises(ValueError):
                list(generate_events(count))
        with tempfile.TemporaryDirectory(prefix="s05-invalid-") as folder:
            path = Path(folder) / "raw.jsonl"
            result = subprocess.run([
                sys.executable, str(ROOT / "telemetry_producer.py"), "--output", str(path),
                "--rate", "nan",
            ], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(path.exists())


if __name__ == "__main__":
    unittest.main()
