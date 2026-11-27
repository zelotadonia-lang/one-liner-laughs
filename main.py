"""One-Liner Laughs entry: writes a single funny line to /output/entry.txt.

The line is deterministic: same bytes on every run, no randomness,
no network, no clock. The judge reads /output/entry.txt (1-200 chars).
"""

import os


def main():
    # ENTRY: one line, 128 characters, three-beat escalation to a dark twist.
    text = "Grandma's will left the house to the dog, the car to the cat, and me the Wi-Fi password, which she changed the morning she died."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
