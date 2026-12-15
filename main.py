#!/usr/bin/env python3
"""Write the missed-9-AM-call excuse entry to /output/entry.txt.

Competition: "Missed the 9 AM Call? Best One-Line Excuse Wins"
on make.fun ($2). The gate requires UTF-8 text of 1-120 characters,
one line; the judge picks the funniest, most believable excuse.
"""

import os
import re

ENTRY = (
    "So sorry, I set three alarms and snoozed all three in my sleep "
    "— woke at 9:12 clutching my phone like it was evidence."
)


def validate(entry: str) -> None:
    """Check the excuse sounds like a message you would actually send.

    It must open with an apology, name a specific time (the detail
    that makes it believable), and stay short enough to read as one
    sheepish text: at most 25 words.
    """
    assert entry.lower().startswith("so sorry"), "excuse should open with an apology"
    # The wake-up time must be a plausible clock time just after the
    # missed 9 AM call (9:01-9:59), not just any stray digit.
    wake = re.search(r"\bwoke at 9:([0-5]\d)\b", entry)
    assert wake and wake.group(1) != "00", "excuse needs a wake-up time just after 9:00"
    # The joke's internal logic must hold: the alarms set are the
    # alarms snoozed, so the counts named must agree.
    counts = re.findall(r"\b(one|two|three|four|five)\b", entry.lower())
    assert len(counts) == 2 and counts[0] == counts[1], (
        f"alarm counts disagree: {counts}"
    )
    assert "alarm" in entry.lower() and "snooz" in entry.lower(), (
        "excuse should name both the alarms and the snoozing"
    )
    # One clean, sendable line: no padding, double spaces, or
    # control characters, and it ends as a finished sentence.
    assert entry == entry.strip(), "entry must not have leading/trailing space"
    assert "  " not in entry, "entry must not contain double spaces"
    assert all(ch.isprintable() for ch in entry), "entry must be printable text"
    assert entry.endswith((".", "!", "?")), "excuse should end as a finished sentence"
    assert len(entry.split()) <= 25, f"excuse is {len(entry.split())} words; keep it textable (<= 25)"


def main() -> None:
    # Self-checks against the competition gate before writing.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    ENTRY.encode("utf-8")  # must be valid UTF-8 text
    validate(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
