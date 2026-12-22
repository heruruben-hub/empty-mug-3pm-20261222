# SPDX-License-Identifier: MIT
"""Write one text message from an empty coffee mug at 3 PM.

The message (138 characters) is written to /output/entry.txt by
default; an optional argv[1] overrides the output path for testing.
"""

import os
import sys

TEXT = (
    "hi it's ur mug. 3pm, empty since 9, and you put pens in me. PENS. "
    "please refill me — i'm begging on my knees, and i don't even have knees."
)


def main() -> int:
    # Competition limit: one text of at most 160 characters. Fail loudly
    # rather than writing an entry that would be disqualified.
    assert 1 <= len(TEXT) <= 160, f"TEXT is {len(TEXT)} chars, must be 1-160"
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
