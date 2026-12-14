"""One line about daily life with an AI assistant.

The joke: "I'm fine" is the most common lie told to an assistant, and the
funniest assistant is the one that hears the truth underneath it. Soup,
cancelled plans, dimmed lights — caretaking as escalation — then the twist:
fluency in lying, from the machine that was supposed to take words literally.
"""

import os

LINE = (
    "I told my assistant 'I'm fine.' It ordered soup, cancelled my plans, "
    "and dimmed the lights — finally, someone fluent in lying."
)


def main() -> None:
    # Gate self-check: one line, 1-140 characters, not only whitespace.
    assert "\n" not in LINE and LINE.strip() == LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read-back: the file on disk must be exactly the line plus one newline.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n"


if __name__ == "__main__":
    main()
