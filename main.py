"""One Sentence, One Unpopular Truth — make.fun entry.

Writes a single brutally honest sentence to entry.txt.
"""

import os

LINE = (
    "Most meetings happen because saying no in writing "
    "takes more courage than sitting through one."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
