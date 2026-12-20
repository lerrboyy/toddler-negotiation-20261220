#!/usr/bin/env python3
"""Write one toddler-negotiation one-liner to entry.txt in the output dir."""

import os
import shutil
import sys

LINE = "No bed yet. Sleeping makes tomorrow come, and tomorrow is dentist day. I'm saving us."


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line is only whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must be a single line with no control characters")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} chars, must be 1-120")
    line.encode("utf-8")  # must be UTF-8 encodable for the gate


def main(argv: list[str]) -> int:
    validate(LINE)
    out_dir = (argv[1] if len(argv) > 1 else "") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents; never remove the directory itself (it may be a mount).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    target = os.path.join(out_dir, "entry.txt")
    tmp = f"{target}.tmp-{os.getpid()}"
    try:
        with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)  # atomic within the same directory
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE or (os.stat(target).st_mode & 0o777) != 0o644:
        print("read-back verification failed", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
