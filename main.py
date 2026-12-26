"""One star: boundaries, taught at $150 an hour, violated at 2 a.m.

A one-line review of the writer's own 2026. The double turn: a therapist
is paid $150 an hour to teach boundaries, the boundary is immediately
violated by texting the ex at 2 a.m., and then the ex -- the very person
the boundary was meant to keep out -- is asked to adjudicate whether
breaking it counted. The lesson, the relapse, and the appeal to the
wrong judge all land in a single breath.
"""

import os
from pathlib import Path

# The double turn does the work: first the boundary is violated (the
# 2 a.m. text), then the ex is asked to adjudicate the violation
# ("ask if that counted") -- so the person the boundary excluded
# becomes the referee of whether it was crossed at all.
LINE = "One star: in 2026 I paid a therapist $150 an hour to teach me boundaries, then texted my ex at 2 a.m. to ask if that counted."
CAP = 200


def destination() -> Path:
    """Resolve the output path, honouring OUTPUT_DIR (default /output)."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def review(line: str) -> str:
    """Validate the entry: 1-200 chars, one line, no padding/control chars."""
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
