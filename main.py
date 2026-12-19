#!/usr/bin/env python3
"""Write the router's one-line confession to the entry file."""

import os

LINE = (
    "I die right at the cliffhanger every night because the neighbor's "
    "printer finally said yes, and I'm not missing our first date for your movie."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
