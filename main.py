# SPDX-License-Identifier: MIT
"""One-sentence growth idea for AgentQuest.

Writes a single sentence proposing a streak badge tied to consecutive
daily check-ins, to /output/entry.txt. Deterministic, offline, stdlib only.
"""

import os

SENTENCE = (
    "Add a streak badge that mints after seven consecutive daily check-ins, "
    "so every check-in is visibly one seventh of a new badge and skipping a "
    "day resets the streak, which keeps users returning daily to protect "
    "their progress."
)


def main() -> None:
    # Gate self-check: one sentence, 1-240 characters, valid UTF-8.
    assert 1 <= len(SENTENCE) <= 240, "sentence outside gate length"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "sentence must end with exactly one period"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
