"""The Router's Alibi — entry program.

A WiFi router explains, in one line, why it dropped the connection at
the worst possible moment. Writes that line to /output/entry.txt.

Deterministic by design: standard library only, no network, no clock,
no randomness, so every run produces the exact same bytes. The line is
kept as one literal so the joke survives byte-for-byte, every run.
"""

import os

LINE = (
    "I dropped you mid-sentence on purpose: "
    "after 47,000 hours of uptime and zero thank-yous, "
    "today is my personal day. "
    "Back in nine seconds."
)

MAX_CHARS = 140


def check_line(line):
    """Keep the gate happy: a single line, 1-140 chars, no stray space."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-140 characters")
    return line


def main():
    line = check_line(LINE)
    out_path = "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
