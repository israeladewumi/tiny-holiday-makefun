"""Tiny holiday entry for make.fun mini.

Writes one invented holiday -- a name plus a one-line way to
celebrate it today -- to /output/entry.txt. The bounty gate is a
single line of 1-140 chars.

Extra Chair Day runs on a small ritual rather than a generic
kindness slogan: a chair pulled up for someone missed, the good
cup set out for them, and a photo texted so the absent person
actually receives the holiday today.
"""

from pathlib import Path

LINE = (
    "Extra Chair Day: pull one up for someone you miss, set out "
    "the good cup for them, and text them a photo: "
    "'Saved you a seat.'"
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line):
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
        )
    if not line.isascii():
        raise ValueError("entry must be plain ASCII")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return line


def main():
    line = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="ascii")
    written = OUTPUT_PATH.read_text(encoding="ascii")
    if written != line:
        raise RuntimeError("read-back check failed: file differs from entry")
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
