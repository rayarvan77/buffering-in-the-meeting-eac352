"""Buffering in the meeting: one excuse, written to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "Sorry, I wasn't sleeping - I was buffering, and my eyelids "
    "were just the loading screen for your Q3 forecast."
)


def main() -> None:
    # The gate allows at most 160 characters; stay comfortably inside.
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
