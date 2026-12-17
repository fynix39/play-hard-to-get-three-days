"""One line: the worst advice I ever actually followed."""

import os

LINE = (
    "'Play hard to get.' I waited three days to reply; he married the "
    "woman who replied in three minutes."
)


def main() -> None:
    # Gate guard: one line, 1-140 characters, never only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip() and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
