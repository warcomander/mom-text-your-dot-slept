"""Your Dot Slept — one text from a mom new to texting.

Deterministic, offline, no input. Writes the single 99-character
message to /output/entry.txt: mom learns maps today, reads her kid's
location dot like a diary, tells dad, and dad is learning maps now.
"""

import os

ENTRY = (
    "I learned maps today. Your dot slept at your ex's. "
    "I told your father. He is learning maps now. Run"
)


def main() -> None:
    assert ENTRY.strip()
    assert 1 <= len(ENTRY) <= 120
    assert len(ENTRY) == 99
    # New-skill discovery first, one-word panic punchline last.
    # Four beats, each one escalation: learned maps, the dot slept at
    # the ex's, father told, father learning maps now — then "Run".
    assert ENTRY.startswith("I learned maps today")
    assert "Your dot slept at your ex's" in ENTRY
    assert "I told your father" in ENTRY
    assert "He is learning maps now" in ENTRY
    assert ENTRY.endswith(". Run")
    assert ENTRY.count(". ") == 4
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
