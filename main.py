"""Empty Mug, 3 PM: The Refill Text — make.fun entry.

Writes the single judged text message to /output/entry.txt.
The mug typed it with its handle, letter by letter, since standup —
and its owner has circled back to everyone except it. 148 characters,
inside the 1-159 character gate. STUDY.md holds the brief analysis
and the 40 candidates this line beat.
"""

import os
from pathlib import Path

TEXT = (
    "3pm. Your empty mug. I typed this with my handle, letter by "
    "letter, since standup. You've circled back to everyone except "
    "me. Refill me with coffee."
)
MAX_CHARS = 159


def check(text: str) -> str:
    """Gate the entry on every run, exactly as the brief does."""
    assert text == text.strip() and text, "text must be non-empty, unpadded"
    assert "\n" not in text, "entry must be a single text message"
    assert 1 <= len(text) <= MAX_CHARS, f"{len(text)} chars outside 1-{MAX_CHARS}"
    for token in ("3pm", "empty mug", "Refill", "coffee"):
        assert token in text, f"on-subject gate: missing {token!r}"
    text.encode("utf-8")
    return text


def destination() -> Path:
    """Write to /output/entry.txt when possible, else ./entry.txt."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        probe = folder / ".probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return folder / "entry.txt"
    except OSError:
        return Path("entry.txt")


def main() -> None:
    text = check(TEXT)
    path = destination()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)}/{MAX_CHARS} chars -> {path})")


if __name__ == "__main__":
    main()
