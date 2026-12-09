"""Wi-Fi Password Punchline Sprint entry.

Writes the chosen one-line joke to /output/entry.txt, exactly as-is,
UTF-8, no trailing newline. Stdlib only, no network, no external reads.
"""

import os

LINE = 'Dad tapes the password under the router "for guests" \u2014 it\'s a Post-it reading just "NO" in red Sharpie.'

OUTPUT_PATH = "/output/entry.txt"


def write_entry(line, path=OUTPUT_PATH):
    """Validate and write one entry line, exactly as-is, no trailing newline."""
    if not 1 <= len(line) <= 140:
        raise ValueError(
            "entry line must be 1-140 characters, got %d" % len(line)
        )
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main():
    write_entry(LINE)


if __name__ == "__main__":
    main()
