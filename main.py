#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse."""
import os

ENTRY = "I didn't drop at 99% to ruin your download; I just love watching you negotiate with a progress bar."

def main():
    assert len(ENTRY) <= 200
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass

if __name__ == "__main__":
    main()
