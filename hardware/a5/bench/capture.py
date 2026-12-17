# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Read one fresh RS56 cycle from stdin. Emit a digital bench record only."""
import argparse
import datetime
import json
import re
import sys
import time

ROW = re.compile(r'RS56 t=(\d+) link=(\d+) key=(-?\d+) angle=(-?\d+) released=(\d+) travel=(\d+) electrical=(\d+)\b')


def verify(lines):
    start = last = None
    phase = consecutive = 0
    down = False
    for line in lines:
        if 'RS56 t=' not in line:
            continue
        m = ROW.search(line)
        if not m:
            raise ValueError("malformed station line")
        stamp, link, key, angle, count, travel, ok = map(int, m.groups())
        if start is None:
            if link != 1 or key or count or not 0 <= angle < 4096 or ok:
                continue
            start = stamp
        if last is not None and not 0 < stamp - last <= 1500:
            raise ValueError("log gap, reboot or repeated timestamp")
        last = stamp
        if link != 1 or not 0 <= angle < 4096 or not 0 <= travel <= 2048:
            raise ValueError("driver or sensor failed")
        if key:
            if phase >= 6 or key != 1 << phase:
                raise ValueError("unexpected key")
            down = True
        elif down:
            phase += 1
            down = False
        if count != phase or ok != int(phase == 6 and travel >= 256 and not key):
            raise ValueError("cycle state mismatch")
        consecutive = consecutive + 1 if ok else 0
        if consecutive == 3:
            return dict(digital_pass=True, released=phase, travel_counts=travel,
                        cycle_ms=stamp-start, last_tick=stamp)
    raise ValueError("incomplete cycle")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("unit", help="local board identifier")
    args = parser.parse_args()
    started = time.monotonic()
    try:
        record = verify(sys.stdin)
    except ValueError as exc:
        record = dict(digital_pass=False, reason=str(exc))
    record.update(unit=args.unit, revision="A5.6", elapsed_s=round(time.monotonic()-started, 2),
                  recorded_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
    print(json.dumps(record))
    sys.exit(0 if record["digital_pass"] else 1)
