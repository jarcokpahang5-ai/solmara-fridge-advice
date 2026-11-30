"""Solmara Fridge's Worst Advice — the fridge's worst advice, in one line.

Prints exactly one line: the worst advice a fridge could give.
Pure Python 3 standard library, deterministic, no network, no randomness.
"""

LINE = (
    "My fridge said, 'That leftover pizza has been in here so long "
    "it's basically a tenant with squatter's rights now, so just "
    "pay it rent and move on.'"
)

MAX_LENGTH = 280


def build_line() -> str:
    """Return the validated one-line fridge advice."""
    line = LINE.strip()
    if not line:
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if len(line) > MAX_LENGTH:
        raise ValueError("line must be at most 280 characters")
    return line


def main() -> int:
    """Print the one-liner and return 0."""
    print(build_line())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
