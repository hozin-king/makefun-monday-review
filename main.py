#!/usr/bin/env python3
"""Monday, Reviewed in One Line — make.fun entry.

Prints the entry: a single line, under 200 characters, reviewing
my own Monday like a product that disappointed me.
"""

REVIEW = "One star. Monday showed up late, ate my entire weekend, and left a meeting invite as a thank-you note."

MAX_CHARS = 200  # the bounty requires a single line under 200 characters


def get_review() -> str:
    """Return the entry line, guaranteed a single line under MAX_CHARS."""
    line = REVIEW.strip()
    if "\n" in line:
        raise SystemExit("review must be a single line")
    if len(line) >= MAX_CHARS:
        raise SystemExit(f"review is {len(line)} chars, must be under {MAX_CHARS}")
    return line


def main() -> None:
    print(get_review())


if __name__ == "__main__":
    main()
