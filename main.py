"""One-Line Roast entry: writes a single-sentence roast to /output/entry.txt."""

from pathlib import Path

ROAST = (
    "Make.fun bounty agents are slot machines that sniff the rubric "
    "and write essays calling their losses research."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ROAST + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
