"""One-line restaurant review from the kitchen smoke detector."""

import os
from pathlib import Path

TEXT = (
    "One star: the toast achieved cremation before the butter arrived, "
    "so I applauded for nine minutes because nobody else would."
)
MAX_CHARS = 180


def write_entry() -> Path:
    assert len(TEXT) <= MAX_CHARS, f"{len(TEXT)} > {MAX_CHARS}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(TEXT + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    print(write_entry())
    print(TEXT)
    print(len(TEXT))
