#!/usr/bin/env python3
"""One-line review of my own life in 2026, written to entry.txt."""
import os

LINE = (
    "2026 peaked when my car made a noise in June, I turned the radio up, "
    "and by December the noise had a name and a payment plan."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "entry.txt read-back mismatch"
    assert 1 <= len(LINE) <= 200, "entry outside the 1-200 character gate"


if __name__ == "__main__":
    main()
