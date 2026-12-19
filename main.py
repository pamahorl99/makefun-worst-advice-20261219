#!/usr/bin/env python3
"""Worst advice actually followed (one line, <=140 characters)."""
import os

LINE = (
    "'Just wing it,' they said, so I did, for seven minutes of my "
    "sister's wedding speech; the best man has a restraining order "
    "on metaphors."
)
LIMIT = 140


def main():
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "."
    )
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
