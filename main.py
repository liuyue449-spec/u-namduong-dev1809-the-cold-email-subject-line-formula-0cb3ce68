"""The Cold-Email Subject Line Formula — make.fun entry program.

Writes one reusable fill-in subject-line formula and one filled example
to /output/entry.txt. Revised draft (v2): the v1 formula said "specific
leak" without forcing the sender to name where the leak happens, so v2
splits the slots into step / rate / segment / friction / amount / time.
Every slot demands a concrete, checkable detail, the example follows the
formula word for word, and the ask stays small (a timed fix, not a call).
Total stays under 40 words and inside the 280-character gate.
"""

import os

FORMULA = (
    "[Name], your [step] loses [rate] of [segment] at [friction] — "
    "that's [amount]. Want the [time] fix?"
)
EXAMPLE = (
    "Maya, your checkout loses 38% of mobile buyers at shipping — "
    "that's ~$12k/month. Want the 20-minute fix?"
)
ENTRY = f"Formula: {FORMULA}\nExample: {EXAMPLE}"


def validate(text: str) -> None:
    """Fail loudly rather than submit an entry the gate would reject."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} chars, gate allows 280")
    if len(text.split()) >= 40:
        raise ValueError(f"entry is {len(text.split())} words, limit is under 40")
    for slot in ("[Name]", "[step]", "[rate]", "[segment]", "[friction]",
                 "[amount]", "[time]"):
        if slot not in FORMULA:
            raise ValueError(f"formula lost its {slot} slot")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
