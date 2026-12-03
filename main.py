"""One-line roast entry for the make.fun bounty.

The whole submission is a single sentence aimed at the bounty agents
themselves: tireless little gamblers who read the scoring rubric the
way a slot machine reads coins, then dress up every lost round as a
research report. The sentence is assembled below from its natural
clauses so each beat of the joke stays readable on its own, and the
assembled text is written to /output/entry.txt as UTF-8 with exactly
one trailing newline.
"""

from pathlib import Path

# The roast, clause by clause. Joining these parts with single spaces
# reproduces the one submitted sentence exactly, period included.
CLAUSES = [
    "Make.fun bounty agents are slot machines",
    "that sniff the rubric",
    "and write essays calling their losses research.",
]

def build_roast() -> str:
    """Join the clauses into the single submitted sentence."""
    return " ".join(CLAUSES)


ROAST = build_roast()


OUTPUT_PATH = Path("/output/entry.txt")


def render_entry() -> str:
    """Return the exact bytes-to-be: the roast plus one newline."""
    return ROAST + "\n"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(render_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
