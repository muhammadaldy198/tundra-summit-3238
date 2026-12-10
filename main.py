# SPDX-License-Identifier: MIT
import os


TEXT = "Short SOL tomorrow to $58.23: BSOL's second straight redemption day, $9.4M on Dec 9, meets a hot CPI at 13:30 UTC."


def resolve_output():
    return os.environ.get("OUTPUT") or "/output/entry.txt"


def main():
    out = resolve_output()
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
