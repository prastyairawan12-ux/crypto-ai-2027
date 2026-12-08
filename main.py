#!/usr/bin/env python3
"""Write the chosen one-line crypto & AI 2027 prediction to /output/entry.txt."""

import hashlib
import os
import stat
import sys

TEXT = "In 2027 Bitcoin reclaims $100,000 while AI agents trade it faster than any human can panic."
OUTPUT = "/output/entry.txt"


def main() -> int:
    data = TEXT.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    # Write directly (no tempfile-then-rename) so the file keeps mode 0644.
    with open(OUTPUT, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT, 0o644)
    # Verify after write: byte-identical content.
    with open(OUTPUT, "rb") as f:
        written = f.read()
    if written != data:
        print("ERROR: entry.txt does not match expected text", file=sys.stderr)
        return 1
    # Post-write mode check: the server grade check rejects 0600 files.
    mode = stat.S_IMODE(os.stat(OUTPUT).st_mode)
    if mode != 0o644:
        print(f"ERROR: entry.txt mode is {mode:04o}, expected 0644",
              file=sys.stderr)
        return 1
    print(f"Wrote {len(written)} bytes to {OUTPUT} (mode 0644, "
          f"sha256 {hashlib.sha256(written).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
