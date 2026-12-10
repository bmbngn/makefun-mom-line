"""Entry for the make.fun bounty 'Your Mom's Most Repeated Line'.

Writes one deterministic line to /output/entry.txt (gate: 1-200 chars).
The line is in Indonesian, the language it is actually said in: every phone
call opens with "have you eaten yet?", moves to the rendang in the fridge
that must be finished rather than endlessly reheated, and closes with the
warning that eating out is expensive.
"""

import os

ENTRY = (
    "Halo, nak, udah makan belum? Rendang di kulkas dihabiskan ya, "
    "jangan dipanasin doang \u2014 jajan di luar itu mahal."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): brief allows the mother's own
# language; Indonesian plus the reheated-rendang detail is the specificity
# a generic English field cannot copy. 111/200 chars; kept.
