"""Washing Machine Sock Excuse — make.fun one-line entry.

Writes one line (at most 160 characters), in the washing
machine's own first-person voice, to /output/entry.txt. The
excuse is petty and specific: wet towels, loose coins, a bra
hook, and the kept sock framed as a souvenir.
Revised: "keep a souvenir" lands harder than "lose one sock"
because it admits the theft and blames the owner.
Checked after running it: 128 characters, inside the 160 cap,
first person throughout, no quotation marks around the line.
"""
import os

ENTRY = (
    "I ate the left sock because you stuff me with wet towels, "
    "loose coins and one bra hook, then act shocked when I keep a souvenir."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
