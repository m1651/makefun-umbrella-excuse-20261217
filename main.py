#!/usr/bin/env python3
"""Write one funny excuse, in an umbrella's own voice, to the entry file.

The competition gate accepts a single UTF-8 line of 1 to 280 characters.
This program assembles that line from its comic beats, validates it
against every gate rule it can check locally, and writes it out.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 280
DEFAULT_OUTPUT = Path("/output/entry.txt")
OUTPUT_ENV_VAR = "ENTRY_OUTPUT"


def opening_beat() -> str:
    """The umbrella denies the charge before confessing to it."""
    return "I didn't vanish;"


def inciting_incident() -> str:
    """The concrete, umbrella-specific detail: a hooked handle misused."""
    return "once you used my hooked handle to fish your keys out of a storm drain,"


def delusion_of_grandeur() -> str:
    """The twist: one rescue rewrites the umbrella's whole job description."""
    return "I promoted myself to rescue equipment"


def punchline() -> str:
    """The quotable closer that turns vanity into an excuse."""
    return "and rescue equipment doesn't do unpaid rain shifts."


def build_line() -> str:
    """Assemble the beats into a single line with clean spacing."""
    beats = [
        opening_beat(),
        inciting_incident(),
        delusion_of_grandeur(),
        punchline(),
    ]
    if any(not beat.strip() for beat in beats):
        raise ValueError("every comic beat must be non-empty")
    line = " ".join(beat.strip() for beat in beats)
    # The delusion and the punchline read as one clause, so join them
    # with an em dash rather than a plain space. Fail loudly if the
    # wording drifts and the join point disappears.
    join_point = "rescue equipment and"
    if join_point not in line:
        raise ValueError(f"expected join point {join_point!r} in assembled line")
    line = line.replace(join_point, "rescue equipment — and", 1)
    return " ".join(line.split())


def validate_line(line: str) -> str:
    """Check the line against the gate rules and return it unchanged."""
    if not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters; limit is {MAX_CHARS}"
        )
    if line != line.strip() or "  " in line:
        raise ValueError("entry line must have no leading/trailing or double spaces")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise ValueError("entry line must not contain control characters")
    if line[-1] not in ".!?":
        raise ValueError("entry line must end with terminal punctuation")
    # Round-trip through UTF-8 so an unencodable character fails here,
    # loudly, instead of at the gate.
    line.encode("utf-8").decode("utf-8")
    return line


def self_check(line: str) -> None:
    """Re-validate the assembled line and sanity-check its comic beats.

    Guards against a future wording edit silently dropping the
    umbrella-specific detail or the punchline's key phrase.
    """
    validate_line(line)
    for required in ("hooked handle", "storm drain", "rescue equipment"):
        if required not in line:
            raise ValueError(f"entry line lost required beat: {required!r}")
    if line.count("rescue equipment") != 2:
        raise ValueError("punchline should echo 'rescue equipment' exactly once")


def resolve_output_path() -> Path:
    """Use the ENTRY_OUTPUT override when set, else the gate's path."""
    override = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    if override:
        return Path(override).expanduser()
    return DEFAULT_OUTPUT


def write_entry(line: str, output_path: Path) -> Path:
    """Create parent directories and write the line with a final newline."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="utf-8")
    return output_path


def main() -> int:
    line = validate_line(build_line())
    self_check(line)
    output_path = write_entry(line, resolve_output_path())
    print(f"wrote {len(line)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
