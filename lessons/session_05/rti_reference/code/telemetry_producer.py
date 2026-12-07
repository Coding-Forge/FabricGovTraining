"""Deterministic synthetic telemetry; JSONL rehearsal only, no network adapter."""

import argparse
from datetime import datetime, timedelta, timezone
import json
import math
from pathlib import Path
import random
import time


FAULTS = ("duplicate", "missing_device", "measurement", "late", "out_of_order", "schema")
BASE_TIME = datetime(2026, 12, 1, tzinfo=timezone.utc)


def utc_text(value):
    return value.isoformat(timespec="seconds").replace("+00:00", "Z")


def generate_events(count=60, seed=5, faults=FAULTS):
    if type(count) is not int or not 1 <= count <= 100_000:
        raise ValueError("count must be an integer from 1 to 100000")
    if type(seed) is not int:
        raise ValueError("seed must be an integer")
    faults = set(faults)
    if faults - set(FAULTS):
        raise ValueError("unknown fault switch")
    rng = random.Random(seed)
    previous = None
    for index in range(count):
        slot = index % 20
        event_time = BASE_TIME + timedelta(seconds=index)
        if slot == 4 and "late" in faults:
            event_time -= timedelta(seconds=180)
        if slot == 5 and "out_of_order" in faults:
            event_time -= timedelta(seconds=10)
        event = {
            "event_id": f"s05-seed{seed}-{index:06d}",
            "device_id": f"DEVICE-{index // 20 % 3 + 1:02d}",
            "site_id": f"SITE-{index // 20 % 2 + 1:02d}",
            "event_time_utc": utc_text(event_time),
            "ingest_time_utc": utc_text(BASE_TIME + timedelta(seconds=index + 2)),
            "temperature_c": rng.randint(150, 350) / 10,
            "status_code": "OK",
            "schema_version": 1,
            "source_system": "s05-synthetic",
        }
        if slot == 1 and "duplicate" in faults:
            event = previous.copy()
        elif slot == 2 and "missing_device" in faults:
            event["device_id"] = ""
        elif slot == 3 and "measurement" in faults:
            event["temperature_c"] = "sensor error"
        elif slot == 6 and "schema" in faults:
            event["schema_version"] = 2
        previous = event.copy()
        yield event


def write_jsonl(events, stream, rate=0):
    if not math.isfinite(rate) or rate < 0:
        raise ValueError("rate must be finite and nonnegative")
    start = time.monotonic()
    count = 0
    for index, event in enumerate(events):
        if rate:
            time.sleep(max(0, start + index / rate - time.monotonic()))
        stream.write(json.dumps(event, sort_keys=True, allow_nan=False) + "\n")
        stream.flush()
        count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--count", type=int, default=60)
    parser.add_argument("--seed", type=int, default=5)
    parser.add_argument("--rate", type=float, default=0, help="Records/sec; 0 is unpaced")
    parser.add_argument("--faults", nargs="*", choices=FAULTS, default=list(FAULTS))
    args = parser.parse_args()
    try:
        if not math.isfinite(args.rate) or args.rate < 0:
            raise ValueError("rate must be finite and nonnegative")
        events = list(generate_events(args.count, args.seed, args.faults))
        with args.output.open("x", encoding="utf-8") as stream:
            count = write_jsonl(events, stream, args.rate)
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Wrote {count} synthetic records to {args.output}; not live ingestion.")


if __name__ == "__main__":
    main()
