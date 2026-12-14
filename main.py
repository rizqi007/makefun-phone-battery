#!/usr/bin/env python3
"""One-line entry written in the voice of a phone battery at 3%."""

import os

ENTRY = (
    "At 3%, I remember every ignored charger, every bright-screen "
    "scroll, and the flashlight you used to find socks at noon."
)


def main():
    line = ENTRY.strip()
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
