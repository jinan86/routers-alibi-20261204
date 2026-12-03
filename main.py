"""The Router's Alibi — entry program.

Writes a single one-line excuse, in the voice of a WiFi router, to
/output/entry.txt. Python 3 stdlib only, deterministic: no network,
no clock, no randomness.
"""

import os


def build_line():
    """Assemble the router's alibi from fragments, joined into one line."""
    fragments = [
        "I dropped you mid-sentence on purpose:",
        "after 47,000 hours of uptime and zero thank-yous,",
        "today is my personal day.",
        "Back in nine seconds.",
    ]
    return " ".join(fragments)


def validate(line):
    """Gate check: one line, 1-139 chars, no trailing whitespace."""
    stripped = line.strip()
    assert 1 <= len(stripped) <= 139, "line must be 1-139 characters"
    assert "\n" not in stripped and "\r" not in stripped, "line must be one line"
    assert line == stripped, "line must not have leading/trailing spaces"
    return stripped


def main():
    line = validate(build_line())
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
