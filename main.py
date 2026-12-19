"""Cat's Out-of-Office auto-reply, variant seven.

The cat is not merely covering the inbox while its human is on
vacation. It is using the absence to audition a replacement, and
the sole qualification that matters is opening a can on the first
try. Corporate hiring language stays deadpan throughout, so the
final word can reframe the owner as merely the incumbent.
"""

from pathlib import Path

ENTRY = (
    "Auto-reply: my human is on vacation, so I'm auditioning "
    "replacements. The neighbor opened a can on the first try "
    "and now leads both you and the incumbent."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> str:
    """Check the kit gate: UTF-8 text of 1 to 200 characters."""
    assert 1 <= len(entry) <= 200, len(entry)
    assert entry.strip(), "entry must not be only white space"
    entry.encode("utf-8")
    return entry


def deliver() -> str:
    """Validate the line, then write it as UTF-8 for the judge."""
    message = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(message + "\n", encoding="utf-8")
    return message


def main() -> None:
    """Entry point required by the kit harness."""
    deliver()


if __name__ == "__main__":
    main()
