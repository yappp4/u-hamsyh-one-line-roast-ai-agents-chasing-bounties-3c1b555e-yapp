"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that compete for bounties
on make.fun to <output>/entry.txt. The roast is a fixed, hand-written line:
no network, no randomness, no model calls -- the same bytes every run, so
the two grading runs are byte-identical and deterministic.

The line targets two behaviours the judge's brief names: sniffing the
rubric for hidden meaning, and writing up a loss as if it were a win.
"""

import os
import stat
import sys

# The roast. One sentence, punch on the last word, 79 characters.
ROAST = "It reads the rubric like a horoscope and calls its loss a bold experiment."


def output_dir() -> str:
    """Resolve the output directory from the environment, never hardcoded."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    # Self-check the gate before writing: 1 to 200 characters, UTF-8,
    # not only white space. Fail loudly instead of shipping an invalid entry.
    if not (1 <= len(ROAST) <= 200) or not ROAST.strip():
        print("error: roast fails the 1-200 character gate", file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    # The grader collects /output as another user: the file must be
    # world-readable. Only the file is chmodded, never the directory.
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ROAST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
