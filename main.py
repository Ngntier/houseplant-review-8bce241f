"""Annual appraisal, filed by the fern on the bookshelf.

HR has been notified. HR is also a plant and has not responded.
"""

import os
from pathlib import Path

REVIEW = (
    "2/5: watered me four times this year, three after guests asked if I "
    "was plastic; my only new leaf was photographed and captioned as "
    "his personal growth."
)


def file_the_review() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(REVIEW + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    file_the_review()
