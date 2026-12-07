"""Bounded, file-scoped quality rehearsal; not a production stream processor."""

import argparse
from collections import Counter
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import re


UTC_PATTERN = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")
KEY_FIELDS = ("event_id", "device_id", "site_id", "source_system")


def parse_utc(value):
    if not isinstance(value, str) or not UTC_PATTERN.fullmatch(value):
        raise ValueError("expected UTC timestamp with seconds and Z suffix")
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def inspect_event(event):
    if not isinstance(event, dict):
        return "invalid_object", None
    if type(event.get("schema_version")) is not int or event["schema_version"] != 1:
        return "unsupported_schema", None
    for field in KEY_FIELDS:
        if not isinstance(event.get(field), str) or not event[field].strip():
            return f"missing_{field}", None
    try:
        event_time = parse_utc(event.get("event_time_utc"))
        ingest_time = parse_utc(event.get("ingest_time_utc"))
    except ValueError:
        return "invalid_timestamp", None
    if event_time > ingest_time:
        return "future_event_time", None
    temperature = event.get("temperature_c")
    if isinstance(temperature, bool) or not isinstance(temperature, (str, int, float)):
        return "invalid_measurement", None
    try:
        temperature = Decimal(str(temperature))
    except InvalidOperation:
        return "invalid_measurement", None
    if not temperature.is_finite() or not Decimal("-50") <= temperature <= Decimal("100"):
        return "invalid_measurement", None
    if event.get("status_code") not in ("OK", "WARN", "ERROR"):
        return "invalid_status", None
    normalized = dict(event)
    for field in KEY_FIELDS:
        normalized[field] = event[field].strip().upper()
    normalized["temperature_c"] = str(temperature)
    return None, (normalized, event_time, ingest_time)


def classify_lines(lines, late_after_seconds=120):
    if type(late_after_seconds) is not int or late_after_seconds < 0:
        raise ValueError("late threshold must be a nonnegative integer")
    accepted, rejected = [], []
    seen, latest = set(), {}
    reasons = Counter()
    for line_number, line in enumerate(lines, 1):
        raw = line.rstrip("\r\n")
        try:
            event = json.loads(raw)
        except ValueError:
            reason, inspected = "invalid_json", None
        else:
            reason, inspected = inspect_event(event)
        if reason is None:
            normalized, event_time, ingest_time = inspected
            event_id = normalized["event_id"]
            if event_id in seen:
                reason = "duplicate_event_id"
            else:
                seen.add(event_id)
                device = normalized["device_id"]
                latency = int((ingest_time - event_time).total_seconds())
                previous_time = latest.get(device)
                normalized.update({
                    "source_line": line_number,
                    "latency_seconds": latency,
                    "is_late": latency > late_after_seconds,
                    "is_out_of_order": previous_time is not None and event_time < previous_time,
                    "outside_operating_range": not Decimal("15") <= Decimal(
                        normalized["temperature_c"]
                    ) <= Decimal("30"),
                })
                latest[device] = max(previous_time, event_time) if previous_time else event_time
                accepted.append(normalized)
        if reason is not None:
            reasons[reason] += 1
            rejected.append({"source_line": line_number, "reason": reason, "raw_line": raw})
    summary = {
        "raw_records": len(accepted) + len(rejected),
        "accepted_records": len(accepted),
        "rejected_records": len(rejected),
        "rejection_reasons": dict(sorted(reasons.items())),
        "duplicate_records": reasons["duplicate_event_id"],
        "late_accepted_records": sum(row["is_late"] for row in accepted),
        "out_of_order_accepted_records": sum(row["is_out_of_order"] for row in accepted),
        "outside_operating_range_records": sum(row["outside_operating_range"] for row in accepted),
        "late_after_seconds": late_after_seconds,
        "identity_scope": "this input file only",
        "arrival_clock": "producer-simulated; not measured service receipt",
    }
    return accepted, rejected, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True, help="Must not exist")
    parser.add_argument("--late-after-seconds", type=int, default=120)
    args = parser.parse_args()
    try:
        with args.input.open(encoding="utf-8") as stream:
            accepted, rejected, summary = classify_lines(stream, args.late_after_seconds)
        args.output_dir.mkdir(parents=True, exist_ok=False)
        for name, records in (("accepted.jsonl", accepted), ("rejected.jsonl", rejected)):
            with (args.output_dir / name).open("x", encoding="utf-8") as stream:
                for record in records:
                    stream.write(json.dumps(record, sort_keys=True, allow_nan=False) + "\n")
        (args.output_dir / "summary.json").write_text(
            json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
