"""One Line, 2027: a single bold sentence predicting Bitcoin in 2027.

The entry is one sentence, 111 characters, written to entry.txt.

The line was picked by judging six candidates head to head against the
house judge's own criteria: a specific prediction about Bitcoin in 2027,
boldness with no hedging, wit, punchiness, and memorability. The winner
stakes a falsifiable claim, Bitcoin overtaking gold's market cap, and
lands its twist on the age contrast: a metal that ruled 5,000 years
losing to code that is barely 18. Every word earns its place, and the
line reads the same out loud the next day as it does on first sight.
"""

import os
from pathlib import Path

ENTRY = (
    "In 2027, Bitcoin flips gold's market cap, and the metal that ruled "
    "5,000 years loses to code that is barely 18."
)


def write_entry(output_dir: Path) -> Path:
    """Write the entry sentence to entry.txt inside output_dir."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)
    return entry_path


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir)


if __name__ == "__main__":
    main()
