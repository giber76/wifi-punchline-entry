#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — one-line joke about Wi-Fi passwords.

Writes a single joke line to /output/entry.txt (1-140 chars, UTF-8).
"""

import os

JOKE = "My Wi-Fi password is 'incorrect', so the router congratulates every wrong guess."

# Gate: entry.txt must be UTF-8 text of 1-140 characters, not only whitespace.
assert 1 <= len(JOKE) <= 140 and JOKE.strip(), "joke violates the 1-140 char gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
