"""Write one unpopular food opinion to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a single sentence that could start a real argument at a
dinner table: it defends ketchup on steak, then turns the defence into an
accusation against the cook. The line is a fixed, deterministic string --
no input, no network, no randomness -- so every run produces the same
bytes.
"""

import os

ENTRY = (
    "Putting ketchup on a steak isn't a crime, "
    "it's a confession that the steak was overcooked."
)

MAX_CHARS = 180  # gate: entry.txt must be 1-180 chars including newline
MAX_WORDS = 25  # judge brief: the opinion "runs to at most 25 words"


def validate(line: str) -> None:
    """Assert the line meets the competition's gate and the judge's brief.

    Gate: /output/entry.txt must be 1-180 chars. Judge brief: the entry
    is a single sentence, at most 25 words, stating an unpopular food
    opinion (criterion 1) that lands in as few words as possible
    (criterion 5, brevity). A line that fails either check is rejected
    before anything is written, so a bad edit can never ship.
    """
    assert line, "entry must not be empty"
    assert line.strip() == line, "entry must not have leading/trailing space"
    assert "\n" not in line, "entry must be a single line"
    assert line.endswith("."), "entry must be one complete sentence"
    assert len(line) + 1 <= MAX_CHARS, (
        f"entry with trailing newline is {len(line) + 1} chars, "
        f"over the {MAX_CHARS} limit"
    )
    words = line.split()
    assert len(words) <= MAX_WORDS, (
        f"entry is {len(words)} words, over the judge brief's "
        f"{MAX_WORDS}-word limit"
    )


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
