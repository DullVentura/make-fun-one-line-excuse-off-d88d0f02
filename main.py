"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
as UTF-8 text: a single line of 1-180 Unicode code points, a deadpan bot
blaming the cache it cleared for the production outage.
Python 3.13, standard library only. Deterministic: same bytes every run.
"""

import os
import sys

EXCUSE = "I cleared the cache so users could finally meet the database personally."

MAX_CHARS = 180  # rules: 1 to 180 characters, counted as Unicode code points


def check_excuse(text: str) -> str | None:
    """Return an error message when the text breaks the rules, else None."""
    if not 1 <= len(text) <= MAX_CHARS:
        return f"excuse length {len(text)} out of range 1-{MAX_CHARS}"
    if not text.strip():
        return "excuse is only whitespace"
    if "\n" in text or "\r" in text:
        return "excuse must be a single line"
    return None


def validate(text: str) -> tuple[str | None, int]:
    """Validate the excuse; return (error or None, char count)."""
    return check_excuse(text), len(text)


def main() -> int:
    error, n_chars = validate(EXCUSE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    # Read it back: a partial or truncated write must never pass silently.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != EXCUSE:
            print("excuse did not round-trip", file=sys.stderr)
            return 1
    print(f"excuse OK: {n_chars} chars, 1 line", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
