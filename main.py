"""The One Percent Excuse — one-line entry.

The program writes exactly one line: the excuse a laptop gives as it
dies at one percent battery. Python 3.13 standard library only.
"""

import os

LINE = (
    "I saved my last one percent just to die in the middle "
    "of your best sentence — you're welcome."
)

# The gate requires 1-200 UTF-8 characters, not only whitespace.
assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
assert "\n" not in LINE
assert LINE.strip() != ""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
