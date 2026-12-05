"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning to send back
to yourself moments before longing BTC at $59,700 with 25x leverage
on the night of 3 December 2026, hours before the dump to $50,855.

Before writing, the entry is validated: it must be exactly one line,
1-280 characters long, and not only whitespace. A line failing any of
these gates is rejected with a ValueError instead of being written.
"""

import os

LINE = (
    "Don't long BTC at $59,700 with 25x at 2 a.m. \u2014 it dumps to "
    "$50,855 by morning, liquidates you in minutes, and your 'quick "
    "scalp' doesn't even count toward the volume event."
)


def validate_line(line: str) -> None:
    """Reject any line that would fail the one-line entry gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 280:
        raise ValueError(
            f"entry must be 1-280 characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
