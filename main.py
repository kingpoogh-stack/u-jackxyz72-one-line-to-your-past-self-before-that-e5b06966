"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning to send back
to yourself moments before longing BTC at $59,700 with 25x leverage
on the night of 3 December 2026, hours before the dump to $50,855.
"""

import os

LINE = (
    "Don't long BTC at $59,700 with 25x at 2 a.m. \u2014 it dumps to "
    "$50,855 by morning, liquidates you in minutes, and your 'quick "
    "scalp' doesn't even count toward the volume event."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
