"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (129 characters) to /output/entry.txt:
the expired-session notice rewritten as a joke whose punchline lands
on its final words.

Stdlib only. No network, no input files, no randomness: the same
bytes on every run.
"""

from pathlib import Path

LINE = (
    "Your session has expired \u2014 it got bored watching you type, "
    "packed up your unsaved work, and left this login screen as a souvenir."
)


def main() -> None:
    # The gate rejects anything outside 1-199 characters or more than
    # one line: fail loudly instead of writing an entry that cannot win.
    if not 1 <= len(LINE) <= 199 or "\n" in LINE:
        raise SystemExit("entry line violates the 1-199 character, one-line gate")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, and the line
    # itself is the whole entry.
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
