#!/usr/bin/env python3
"""Write the coffee machine's Monday excuse to /output/entry.txt"""

import os

ENTRY = "Sorry I'm slow — I spent Sunday unplugged, and on Mondays I'm still emotionally in power-saving mode."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

def verify():
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        content = f.read()
    lines = content.splitlines()
    char_count = len(ENTRY)  # exclude trailing newline
    print(f"line_count={len(lines)} char_count={char_count}")
    print(f"content={content!r}")
    return lines, content, char_count

write_entry()
verify()
