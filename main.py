"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os

ENTRY = (
    "Formula: Saw [specific detail] — [measurable result] for [similar team]?\n"
    "Example: Saw BrightSmile's 3 clinics still phone-book cleanings — "
    "we filled 214 empty slots for a 4-clinic dental group?"
)


def check_entry(text: str) -> None:
    """Guard the competition gate: 1-280 characters, under 40 words total."""
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    words = len(text.replace("—", " ").split())
    assert words < 40, f"entry is {words} words"


def main() -> None:
    check_entry(ENTRY)
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        # Local test fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
