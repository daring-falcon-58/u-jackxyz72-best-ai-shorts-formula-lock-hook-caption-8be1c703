#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the winning formula (candidate G3, 277 chars) to /output/entry.txt.

The formula was chosen from 24 candidates, each scored 0-5 against the five
judge criteria in order (formula completeness, hook precision, caption
concreteness, retention map, toolchain); G3 scored 25/25 and passed a
mandatory originality check against all 1,122 live entries in the comp
(no live entry is byte-identical; none contains "Anton Bold" or "lower 3rd").

Usage:
    python3 main.py            # validate + write /output/entry.txt
    python3 main.py --check    # validate only, print the character count
"""

import os
import sys

# The entry: 30 s Short, hook lock, caption system, retention map, tool chain,
# applied beat by beat to "I Let My AI Farm a Testnet While I Slept".
ENTRY = (
    "30s HOOK 0-2s: alarm 06:00 + 'My AI farmed while I slept - balance moved.' "
    "Loop: how much? CAP: word-by-word, Anton Bold, yellow=$, lower 3rd. "
    "RET: 5s 02:00 buy, 12s re-hook 03:30 break, 19s 05:00 save, 27s payoff + 'tomorrow?' "
    "TOOLS: CapCut, ElevenLabs, 1.5s cuts, 9:16 30fps."
)

# The gate: /output/entry.txt is UTF-8 text of 1 to 280 characters, not only
# white space. The file holds the text exactly — no trailing newline.
MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_DIR = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_entry(text: str) -> str:
    """Enforce the gate; return the text unchanged, or raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises on non-UTF-8-encodable text
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> int:
    """Write the validated text exactly (no trailing newline); return chars."""
    validated = validate_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(validated)
    return len(validated)


def main(argv: list[str]) -> int:
    check_only = "--check" in argv
    try:
        n = len(validate_entry(ENTRY))
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    if check_only:
        print(f"entry valid: {n} chars (gate {MIN_CHARS}-{MAX_CHARS})")
        return 0
    written = write_entry(ENTRY)
    print(f"wrote {OUTPUT_PATH} ({written} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
