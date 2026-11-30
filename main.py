#!/usr/bin/env python3
"""washing-machine-says: write the funniest thing a washing machine would say.

Writes one short first-person line, in the machine's voice, to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, not only whitespace.

The line: the machine as a discreet professional — it has seen the evidence
in the drum, rinsed it, and keeps the gossip. Voice is smug-but-loyal all the
way through, the laugh turns on "I am professional", and every word is doing
work: no throat-clearing, no sock-thief / lost-coin / spin-cycle cliche.
"""

import os

LINE = "I know what you did last night. The stains confessed. I rinsed them anyway, because I am professional."


def main() -> None:
    # Gate guard: never emit a line the sealed scorer would reject.
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry line is {len(text)} chars, outside the 1-280 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
