"""One reply that ends any group-chat argument.

Writes a single deadpan mock-official ruling to /output/entry.txt.
Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = (
    "Official ruling: you're both right, you're both wrong, "
    "and I'm ordering pizza. Case closed."
)

# Gate (RULES.txt): 1-280 chars, at most 25 words, one message.
assert 1 <= len(LINE) <= 280
assert len(LINE.split()) <= 25


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
