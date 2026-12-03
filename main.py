#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan.

Writes a short seven-day desk-break plan for office workers to
$OUTPUT_DIR/entry.txt (default /output). One routine per day, five
minutes or less, no equipment, seated or standing at a desk.
Standard library only.
"""

import os
import stat
import sys
import tempfile

PLAN = """Seven-Day Desk-Break Plan

Day 1 - Neck & shoulders, 10am: Sit tall, roll shoulders back 10 times. Tilt right ear to right shoulder, hold 20 seconds; repeat left.
Day 2 - Eye rest, after lunch: Look 6 metres away for 20 seconds, blink slowly 10 times. Repeat twice, then close eyes for 10 seconds.
Day 3 - Posture, 3pm: Stand, feet hip-width apart. Squeeze shoulder blades together 5 seconds, relax; repeat 6 times. Sit, feet flat.
Day 4 - Breathing, before meetings: Breathe in 4, out 6, 6 rounds. Shoulders down, jaw relaxed, hands in lap.
Day 5 - Back & hips, 10am: Stand behind your chair, hold its back, step one foot back, press heel down 20 seconds; switch sides. Sit, arch lower back 5 times.
Day 6 - Wrists & hands, 3pm: Arms forward, palms down. Pull fingers back gently with the other hand, hold 15 seconds each side. Make 10 slow fists.
Day 7 - Full reset, end of day: Stand tall, reach arms overhead, hold 20 seconds. Roll shoulders back 10 times, then breathe in 4, out 6, 4 rounds.
"""


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    text = PLAN
    if not text.strip():
        print("error: plan text is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > 1000:
        print(f"error: plan text is {len(text)} characters, over the 1000 limit",
              file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-",
                                    suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    with open(target, "rb") as fh:
        written = fh.read()
    if written != data:
        print("error: written file does not match the plan text",
              file=sys.stderr)
        return 1
    mode = stat.S_IMODE(os.stat(target).st_mode)
    if mode != 0o644:
        print(f"error: entry.txt mode is {oct(mode)}, expected 0o644",
              file=sys.stderr)
        return 1

    print(f"wrote {target} ({len(text)} characters, mode 0644)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
