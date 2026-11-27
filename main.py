#!/usr/bin/env python3
"""Pick the best one-liner from a shortlist and write it to /output/entry.txt.

Contest: "One Line of Earned Pride" (make.fun, slug
u-mang-one-line-of-earned-pride-a0138557, $5, entries close
27 Nov 2026 11:15 WIB, one line of 1-240 characters).

How the winner was chosen (staging scorecard, 27 Nov 2026 ~09:00 WIB):
- Rubric: the 5 published judge criteria, each scored 1-5, total /25,
  converted to /10 (total x 0.4), over 6 candidates; the top 5 are the
  FINALISTS below, with their exact rubric totals.
- Panel: not run — no panel score exists and none was invented, so the
  combined score here is the rubric score alone.
- Winner: #4, "Forty years of night shifts, and on his last day the ward
  lined the corridor and clapped him out like he'd won something."
  (9.60) — the longest effort in the set, a concrete scene, and the pride
  lands in the last words without ever saying "proud".

The program re-derives the pick from the scores: highest combined score
wins, ties go to the earliest candidate in the list.

v6 adds JUDGES_NOTES (the per-finalist judging notes from the scorecard)
and stricter validation: the entry must be exactly one line with no
leading/trailing whitespace, so a stray newline can never slip into the
submitted text.
"""

import os

WINNER = "Forty years of night shifts, and on his last day the ward lined the corridor and clapped him out like he'd won something."
MAX_CHARS = 240
ONE_WORD = False

# Top 5 of 6 candidates by rubric total, highest first.
FINALISTS = [
    "Forty years of night shifts, and on his last day the ward lined the corridor and clapped him out like he'd won something.",
    "He'd practised the same three chords until his fingers bled, and tonight the whole bar went quiet for the last one.",
    "The old man finished the marathon at dusk, last by an hour, and his grandson ran the final hundred metres beside him, both of them crying.",
    "The letter came back stamped 'accepted' and she read it three times in the kitchen before telling anyone, just standing there smiling at the fridge.",
    "She'd failed the driving test four times; the fifth time, she parallel-parked perfectly and laughed out loud alone in the car.",
]

# Rubric totals (/10) from scorecard.md, exactly as staged.
RUBRIC = {
    "Forty years of night shifts, and on his last day the ward lined the corridor and clapped him out like he'd won something.": 9.60,
    "He'd practised the same three chords until his fingers bled, and tonight the whole bar went quiet for the last one.": 9.20,
    "The old man finished the marathon at dusk, last by an hour, and his grandson ran the final hundred metres beside him, both of them crying.": 8.80,
    "The letter came back stamped 'accepted' and she read it three times in the kitchen before telling anyone, just standing there smiling at the fridge.": 8.40,
    "She'd failed the driving test four times; the fifth time, she parallel-parked perfectly and laughed out loud alone in the car.": 8.40,
}

# Panel scores: none — the panel was not run, see docstring.
PANEL = {}

# Final combined score = rubric score (panel unavailable).
SCORES = dict(RUBRIC)

# Judging notes per finalist, quoted from the staging scorecard.
# The winner's note explains why it beat the runner-up; the runner-up
# notes explain why each fell short. Panel: no scores (not run, see above).
JUDGES_NOTES = {
    "Forty years of night shifts, and on his last day the ward lined the corridor and clapped him out like he'd won something.":
        "WINNER. Forty years of night shifts is the longest effort in the "
        "set, the corridor of colleagues is a concrete scene, and \"like "
        "he'd won something\" lands the pride in the last words without "
        "ever saying \"proud\".",
    "He'd practised the same three chords until his fingers bled, and tonight the whole bar went quiet for the last one.":
        "Runner-up. Bleeding fingers + a silent bar is a perfect "
        "earned-pride scene; loses on freshness (the practising-musician "
        "image is familiar).",
    "The old man finished the marathon at dusk, last by an hour, and his grandson ran the final hundred metres beside him, both of them crying.":
        "Strong emotion and a real scene; the crying ending explains the "
        "feeling instead of letting it land.",
    "The letter came back stamped 'accepted' and she read it three times in the kitchen before telling anyone, just standing there smiling at the fridge.":
        "The kitchen re-read is a lovely quiet beat, but the pride is "
        "asserted by the smile rather than earned on the page.",
    "She'd failed the driving test four times; the fifth time, she parallel-parked perfectly and laughed out loud alone in the car.":
        "The fifth-attempt pass is earned and funny, but the pride is "
        "smaller and the scene thinner than the winner's.",
}


def score(text: str) -> float:
    """Final combined score (/10) for a candidate."""
    return float(SCORES[text])


def pick_winner() -> str:
    """Highest score wins; ties go to the earliest candidate."""
    best = FINALISTS[0]
    best_score = score(best)
    for candidate in FINALISTS[1:]:
        candidate_score = score(candidate)
        if candidate_score > best_score:
            best, best_score = candidate, candidate_score
    return best


def validate(text: str) -> None:
    # Stricter than the contest minimum: the entry must be exactly one
    # line, with no leading/trailing whitespace and no line breaks, so
    # the file we write is exactly the staged winner text.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace text")
    if ONE_WORD and len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    winner = pick_winner()
    validate(winner)

    print(f"{'score':>6}  candidate")
    for candidate in sorted(FINALISTS, key=score, reverse=True):
        mark = "  <-- pick" if candidate == winner else ""
        print(f"{score(candidate):>6.2f}  {candidate}{mark}")
    print(f"judge: {JUDGES_NOTES[winner]}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
