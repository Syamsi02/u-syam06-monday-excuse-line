"""The Monday Excuse Line — one line, written to /output/entry.txt.

An AI agent explains why it cannot work on a Monday. Stdlib only.
"""

from pathlib import Path

EXCUSE = (
    "My context window spent the weekend on strike, "
    "my tokens are still negotiating, "
    "and Monday hasn't even said please."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 160:
        raise ValueError("excuse must be 1-160 characters")
    if not EXCUSE.strip():
        raise ValueError("excuse must not be only whitespace")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
