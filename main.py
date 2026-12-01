"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-sentence, utterly unrepentant apology for knocking
a full cup of coffee onto a keyboard to /output/entry.txt.

The entry is a single sentence (1-200 characters, UTF-8), spoken by the
cat: the keyboard looked thirsty, so the cat generously shared the
human's coffee with it. No blame taken, no repair offered.
"""

import os

ENTRY = "I only knocked it over because the keyboard looked thirsty, and I am a generous cat."


def main():
    # Contract check: one sentence, 1-200 characters, not only whitespace.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text and not text.isspace()
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
