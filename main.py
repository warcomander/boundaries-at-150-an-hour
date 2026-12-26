"""One star: boundaries, taught at $150 an hour, violated at 2 a.m.

A one-line review of the writer's own 2026: a therapist is paid by the
hour to teach boundaries, and the graduate immediately asks the very
person the boundary was for whether breaking it counted.
"""

import os
from pathlib import Path

# The double turn does the work: the boundary is broken, and then the ex
# is asked to arbitrate the breakage.
LINE = (
    "One star: in 2026 I paid a therapist $150 an hour to teach me "
    "boundaries, then texted my ex at 2 a.m. to ask if that counted."
)
CAP = 200


def destination() -> Path:
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def review(line: str) -> str:
    # The gate is one breath: 1-200 UTF-8 characters, one line, no padding.
    if not 1 <= len(line) <= CAP:
        raise ValueError(f"review runs {len(line)} characters, cap is {CAP}")
    if "\n" in line or "\r" in line or line != line.strip():
        raise ValueError("review must arrive as a single unpadded line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("review carries a control character")
    return line


def main() -> None:
    destination().write_text(review(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
