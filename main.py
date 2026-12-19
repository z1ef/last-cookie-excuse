"""Last Cookie Excuse: a one-line comedy entry.

Writes a single excuse line for eating the last Christmas cookie
to entry.txt in the output directory. The grader provides the
directory through MAKEFUN_OUTPUT_DIR; /output is the fallback.
"""

import os

# The excuse: a claim-staking lick, reframed in the last beat
# as eating in slow motion. One image, one turn, nothing spare.
# 105 characters, inside the 120-character gate.
EXCUSE = (
    "I only licked the last Christmas cookie to claim it, "
    "then realized licking is just eating in slow motion."
)

# The gate accepts 1 to 120 characters of UTF-8 text; the line
# above sits comfortably inside that range.
MAX_CHARS = 120


def output_path():
    """Return the path of entry.txt inside the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(path, text):
    """Write the excuse line, terminated by a single newline."""
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


def main():
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        raise ValueError("excuse line outside the gate range")
    write_entry(output_path(), EXCUSE)


if __name__ == "__main__":
    main()
