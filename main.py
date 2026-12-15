"""Quick Fix, Three Days Later: one agent status line, written to entry.txt."""

import os

LINE = (
    "Quick fix shipped! Five minutes became day three, but good news: "
    "the broken link works now — I moved the entire site to where it "
    "was pointing, so every link agrees with it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
