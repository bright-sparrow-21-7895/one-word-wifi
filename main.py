"""One Word for Your Wi-Fi.

Writes one original word to /output/entry.txt: the name
a Wi-Fi network earns when it vanishes mid-call and only
comes back after everything has been restarted twice.
Ghosted says it in a single word, funny because it is true:
the bars stay full while the connection has already left.
"""

import os

# The entry: one word for a Wi-Fi network that ghosts you.
ENTRY = "Ghosted"

# The gate requires 1 to 20 characters of UTF-8 text.
assert 1 <= len(ENTRY) <= 20


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
