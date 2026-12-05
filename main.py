"""Rapid BTC Call Sprint entry for @berkahmuse.

Writes one committed Bitcoin call to /output/entry.txt.
The call: after the break below $46,000 flushed leveraged longs and
reset funding, crowded shorts fuel a relief squeeze back up.
"""

from pathlib import Path

CALL = (
    "BTC reclaims $48,800 within 72 hours: the break under $46k flushed "
    "leveraged longs, funding reset, and crowded shorts now fuel a sharp "
    "relief squeeze."
)


def output_path() -> Path:
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    local_dir = Path.cwd() / "output"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    assert 1 <= len(CALL) <= 160, len(CALL)
    assert CALL.strip() == CALL and "\n" not in CALL
    output_path().write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
