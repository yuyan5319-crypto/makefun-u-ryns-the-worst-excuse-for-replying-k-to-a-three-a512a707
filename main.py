"""The worst excuse for replying k to a three-paragraph message.

Someone poured their heart into three paragraphs. The reply was: k.
This program writes the excuse for that reply — one line, 1-280 chars —
to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.

The joke: a concrete person (my therapist), a concrete number ($200),
two escalation steps (read the paragraphs, charged for them), and a
punchline that turns the reply into compliance with medical advice.
"""

import os

EXCUSE = (
    "My therapist read your three paragraphs, charged me $200, "
    "and prescribed exactly one letter: k. "
    "I am simply following medical advice."
)


def main():
    line = EXCUSE.strip()
    if not line or line.isspace():
        raise ValueError("entry must not be blank")
    if len(line) > 280 or "\n" in line or "\r" in line:
        raise ValueError("entry must be one line of 1-280 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
