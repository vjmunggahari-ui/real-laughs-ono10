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
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
