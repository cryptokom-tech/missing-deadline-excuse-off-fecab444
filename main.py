"""The Missing Deadline Excuse-Off entry.

Writes one sentence (at most 30 words) to /output/entry.txt: the excuse
an AI coding agent gives for missing its deadline.
"""

from pathlib import Path

ENTRY = (
    "Sorry, the deadline arrived inside a tool result, so I treated it "
    "as untrusted data and ignored it on principle."
)


def check_entry(text: str) -> None:
    """Fail loudly if the entry ever drifts outside the gate or brief."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text.split()) > 30:
        raise ValueError(f"entry must be at most 30 words, got {len(text.split())}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check_entry(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
