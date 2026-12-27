"""Entry for One Polite Rule for the Office Microwave.

Writes the one-line entry to $OUTPUT_DIR/entry.txt (default /output).
Stdlib only; the line is checked against the competition limit first.
"""
import os
from pathlib import Path

LIMIT: int = 160
LINE = "Kindly cover your food, wipe your splatters, and never reheat fish - we all have meetings, but only one of us chose violence at lunch."

def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
