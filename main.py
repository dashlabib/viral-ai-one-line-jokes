"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke as plain text to /output/entry.txt.
Python stdlib only, no network, deterministic.
"""

import os

JOKE = (
    "My AI therapist diagnosed me in 0.3 seconds, then charged me for "
    "the full hour and called it efficiency."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
