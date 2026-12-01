"""Sell Ice to a Penguin in One Line.

The pitch: a penguin already stands on free ice, so the sale cannot be
about the ice itself -- it has to be about the upgrade. The line sells
premium, hand-carved, single-origin glacier ice as a luxury good, with
the joke landing on the certificate: certified ten percent colder than
the very ice the penguin is standing on. Setup, then a sharp turn.
"""

import os

# One line, at most 199 characters, no trailing newline: the file holds
# exactly the line the judge reads.
LINE = (
    "Why chip your own iceberg? This cube is hand-carved, single-origin "
    "glacier ice, aged ten thousand years and certified ten percent "
    "colder than the ice you are standing on, delivered to your feet."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
