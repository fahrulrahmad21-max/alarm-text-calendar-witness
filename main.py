"""Entry for make.fun bounty "The 5 A.M. Alarm Clock Text-Off".

The alarm texts like a witness: snooze it again and it reports you
to your own calendar.
"""

SETUP = "5:00 A.M. — rise and shine."
TURN = "Snooze me again"
PUNCHLINE = "and I'm telling your calendar you were awake for this."

LINE = f"{SETUP} {TURN} {PUNCHLINE}"

MAX_CHARS = 140
assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is {MAX_CHARS}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
