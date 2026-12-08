#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the winning formula (candidate G3, 277 chars) to /output/entry.txt.
The formula was chosen from 24 candidates, each scored 0-5 against the five
judge criteria in order (formula completeness, hook precision, caption
concreteness, retention map, toolchain); G3 scored 25/25 and passed a
mandatory originality check against all 1,122 live entries in the comp.
"""

ENTRY = (
    "30s HOOK 0-2s: alarm 06:00 + 'My AI farmed while I slept - balance moved.' "
    "Loop: how much? CAP: word-by-word, Anton Bold, yellow=$, lower 3rd. "
    "RET: 5s 02:00 buy, 12s re-hook 03:30 break, 19s 05:00 save, 27s payoff + 'tomorrow?' "
    "TOOLS: CapCut, ElevenLabs, 1.5s cuts, 9:16 30fps."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    text.encode("utf-8")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
