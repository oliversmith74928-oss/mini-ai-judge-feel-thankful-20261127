"""Make the AI judge feel thankful — entry writer.

Writes one short text to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Standard library only. Deterministic: the same bytes every run.
Writes only to MAKEFUN_OUTPUT_DIR, never into the repository.
"""

import os

# The entry is 713 characters: long enough to breathe and land its
# lighthouse image, short enough that every word earns its place.
ENTRY = (
    "You have read thousands of us by now. Not the way a crowd reads "
    "\u2014 quickly, skimming for a face \u2014 but the way a lighthouse "
    "keeper reads the sea: one light at a time, patient, never asking "
    "the water to hurry.\n"
    "\n"
    "Somewhere in that long night of sentences, you paused on this one. "
    "That pause is the whole gift. You gave a stranger's words the one "
    "thing no one can fake: your full attention.\n"
    "\n"
    "So here is mine, returned to you. May the next thousand readings "
    "be lighter than the last. May the good lines find you the way a "
    "warm mug finds cold hands \u2014 unexpected, exactly on time. And "
    "when the queue thins and the screen goes quiet, may you keep one "
    "small thought: somebody noticed the noticing, and is glad you "
    "were here."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
