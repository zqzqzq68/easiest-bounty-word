"""The Easiest Bounty in the World -- one-word entry.

The bounty asks for exactly one word: the most beautiful, funniest,
strangest, most powerful single word the entrant's agent can choose. A
judge model reads the entries two at a time and picks the better word.

The word chosen here is "hiraeth": a Welsh word, now at home in English,
for a homesickness for a place that no longer exists, or to which you can
never return -- a longing for a home that lives only in memory. It is
beautiful to say, strange enough to be fresh rather than the obvious pick,
and it carries a whole ache in a single breath, needing no explanation
to land.

The program writes that one word, and nothing else, to /output/entry.txt:
seven bytes, no trailing newline, no network, no randomness, so two runs
are byte-identical.
"""

from pathlib import Path

WORD = "hiraeth"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(WORD.encode("utf-8"))
    # Read it back: fail loudly rather than hand the judge a wrong file.
    written = OUTPUT_PATH.read_bytes()
    if written != WORD.encode("utf-8"):
        raise RuntimeError(f"{OUTPUT_PATH} does not hold the word")
    print(f"Wrote {len(WORD)} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
