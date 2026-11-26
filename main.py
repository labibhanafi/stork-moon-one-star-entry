#!/usr/bin/env python3
"""The Moon Gets One Star — make.fun entry program.

Writes one one-star review of the Moon (118 characters, <= 120) to
/output/entry.txt, deterministically, byte-identical on every run.

The review (chosen in stork-moon-one-star-build-state.md, 24/25 on the
judge's five criteria):
  - a real one-star review format: star rating, grievance, verdict
  - a Moon-only grievance: the Moon follows you home every night
    (the moon-follows-you illusion), never the obvious crater/cheese/
    brightness jokes the judge penalises
  - two laughs: the police call, and "would not orbit again"
"""

import hashlib
import os
import sys

# The entry text, exactly as scored in the build-state file.
# 118 characters, 128 bytes UTF-8. No trailing newline: a newline would
# count as an extra character against the 120-character gate.
ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 Follows me home every night. "
    "Called the police. They said it's 'just the Moon.' "
    "One star, would not orbit again."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 120):
        print(f"entry length {len(text)} out of gate range 1-120", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace only", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and verify: the file on disk must be byte-identical to
    # the intended entry, otherwise the gate could see something else.
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    if on_disk != text.encode("utf-8"):
        print("verification failed: file on disk differs from entry",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(on_disk).hexdigest()
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, "
          f"{len(text.encode('utf-8'))} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
