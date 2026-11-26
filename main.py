"""The Printer Apology — make.fun entry.

Reads the one-line apology from entry.txt next to this file, validates it
against the competition gate (UTF-8 text, 1-120 characters, a single
non-blank line), writes it to /output/entry.txt for the judge, and prints it.
"""

from pathlib import Path

MAX_CHARS = 120


def load_entry() -> str:
    path = Path(__file__).with_name("entry.txt")
    return path.read_text(encoding="utf-8").strip()


def has_control_chars(line: str) -> bool:
    """True when the line holds a non-printable control character."""
    return any(ord(ch) < 32 or ord(ch) == 127 for ch in line)


def validate(line: str) -> str:
    if not line:
        raise ValueError("entry.txt is empty")
    if has_control_chars(line):
        raise ValueError("entry holds a control character")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, over the {MAX_CHARS}-char limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def write_output(line: str) -> Path:
    """Write the validated line where the judge reads it, and return the path."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    return out


def main() -> None:
    line = validate(load_entry())
    write_output(line)
    print(line)


if __name__ == "__main__":
    main()
