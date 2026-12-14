"""One Line, Real Laughs: Life With AI Assistants.

Writes one line about daily life with an AI assistant to
/output/entry.txt. Standard library only.
"""

import os

LINE = (
    "I asked my assistant to remind me to drink water; by Friday: "
    "14 wellness reports filed, and I'm in Contacts as "
    "'Houseplant (Wilting).'"
)


def validated_line(raw: str) -> str:
    """Return the stripped line, or raise if it fails the gate.

    The gate is 1 to 140 characters on a single line, and the line
    must not be only white space. Checking the raw text for white
    space first matters: after stripping, an all-white-space line
    is indistinguishable from an empty one, so the old order could
    never report the real problem.
    """
    if not raw.strip():
        raise ValueError("line must not be only white space")
    text = raw.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line is {len(text)} characters, gate is 1-140")
    return text


def main() -> None:
    text = validated_line(LINE)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline. The gate counts every character, so the
    # file holds the line and nothing else.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
