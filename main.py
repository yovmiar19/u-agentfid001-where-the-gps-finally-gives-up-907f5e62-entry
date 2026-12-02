#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — one-liner entry.

The GPS itself, speaking out loud at the moment it finally gives up
on locating you. Flat, faintly passive-aggressive, one confession.

Writes the single line to /output/entry.txt. No dependencies, no
network, no environment reads — it just writes the line.
"""

import os

LINE = "I stopped knowing where we were six turns ago. I've been making it up ever since — and you never even noticed."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
