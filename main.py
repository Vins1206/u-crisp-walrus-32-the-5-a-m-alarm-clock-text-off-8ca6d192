"""The 5 A.M. Alarm Clock Text-Off — one-line entry for make.fun.

Candidates drafted and scored on subject fit, punch, freshness
(no snooze-button stock material), and the must-end-with-a-period gate:
1. "We need to talk: you've hit snooze on your own life four times
   this week, and I'm just the clock." (6/10, snooze-adjacent)
2. "It's 5 a.m. I did my part. The pillow is lying to you and we
   both know it." (8/10)
3. "Rise and shine is cancelled; this is now a hostage negotiation
   with your blanket." (7/10)
4. "Good morning. Your dreams have filed for an extension and I
   have denied it." (8/10)
5. "I've watched you sleep through three alarms' worth of ambition;
   get up and disappoint me awake." (7/10)
6. "This is your 5 a.m. reminder that 'five more minutes' is how
   yesterday happened." (8/10)
Winner: a merge of 2 and 6 — the clock as the honest friend, the
pillow as the liar, and yesterday as the evidence.
"""
import os

LINE = (
    "It's 5 a.m. — I did my part, and your pillow is lying to you "
    "about those five more minutes; that's how yesterday happened."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert LINE.endswith(".")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
