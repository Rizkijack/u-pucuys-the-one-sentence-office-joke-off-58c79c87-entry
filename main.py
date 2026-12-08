"""Office joke entrypoint.

Writes the competition's one-sentence office joke to the grader's output
file, ``/output/entry.txt``. When ``MAKEFUN_OUTPUT_DIR`` is set (local runs),
that directory is used instead so the program is testable anywhere.
The output is a fixed string: no clock, no randomness, no network, so
every run writes byte-identical text.
"""

import os
from pathlib import Path

JOKE = (
    "My manager keeps saying we're a family, which explains why the "
    "performance review felt like a custody hearing."
)


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Bytes, not text mode: a text-mode write translates "\n" to the
    # platform line ending, bytes keep the output identical everywhere.
    path.write_bytes((JOKE.strip() + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
