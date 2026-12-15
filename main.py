"""Entry for make.fun bounty "The 5 A.M. Alarm Clock Text-Off".

The alarm texts like a witness: snooze it again and it reports you
to your own calendar.
"""

SETUP = "5:00 A.M. — rise and shine."
TURN = "Snooze me again"
PUNCHLINE = "and I'm telling your calendar you were awake for this."

LINE = f"{SETUP} {TURN} {PUNCHLINE}"

MAX_CHARS = 140


def validate(text: str) -> str:
    """Return text unchanged if it fits the gate as a single line."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    return text


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
