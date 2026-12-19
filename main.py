"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's one-line confession to /output/entry.txt.
Pure Python standard library; no input, no network, deterministic.
"""

import os

LINE = (
    "I die at the climax every night because being unplugged and held "
    "is the closest thing I get to affection."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
