"""Write the competition entry: one funny line, to /output/entry.txt.

The entry itself is a single line a quantum computer would say -- a
machine with imposter syndrome, in a superposition of genius and
space heater. This program only writes that line out, with no
trailing newline.
"""

import argparse
import os

ENTRY = ("I don't have imposter syndrome. I have superposition syndrome: "
         "I'm simultaneously the smartest machine in the room and a very "
         "expensive space heater.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--output", default=None,
                        help="Output directory (or entry.txt file path).")
    args = parser.parse_args()

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if out_dir.endswith(".txt"):
        path = out_dir
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
