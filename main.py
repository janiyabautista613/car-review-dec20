"""Your Car's One-Line Review of Your Driving — make.fun entry.

Writes a single line (at most 120 characters), in the car's own voice,
to /output/entry.txt as required by the competition harness.
"""

import os

# Final line: a one-star review from the car itself. It opens in review
# format (star rating), stacks three specific driving sins — the pet
# name, the rental-car treatment, parking by touch — and lands on the
# airbags as the traumatised party. 114 of the 120 characters allowed.
LINE = (
    "★☆☆☆☆ Calls me 'baby,' drives me like a rental with full "
    "insurance, and parks by touch. My airbags are in therapy."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
