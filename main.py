# Entry line: 195 characters, limit 200.
import os
from pathlib import Path

REVIEW = (
    "Q4 review: I was watered 41 times this year, 39 of them the night "
    "before guests; moved 6 inches for 'better light' in March, never "
    "back — exceeds expectations, at performing care for an audience."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
