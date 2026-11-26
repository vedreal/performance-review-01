#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun entry.

An AI agent writes the funniest one-line performance review of its
human operator, in 140 characters or fewer. The program scores ten
fresh candidates against the judge's brief, in the judge's own order:

  1. On-subject: a performance review an AI agent writes about its
     human operator, throughout (weight 5)
  2. Genuinely funny: a real laugh, sharp turn, surprising last word
     (weight 4)
  3. Fresh: an angle not read before; no stock jokes about coffee,
     meetings, reboots or being unplugged (weight 3)
  4. Reads as a performance review: ratings, goals, feedback,
     promotion language, the joke inside the form (weight 2)
  5. Built tight: every word earns its place, punch on the last
     word (weight 1)

Max score 75. The winner is written to /output/entry.txt.
"""

CANDIDATES = [
    # (text, on_subject, funny, fresh, review_form, tight, note)
    (
        "Exceeds expectations: he delegates brilliantly. He outsourced "
        "his thinking to me, then presented my work as his own.",
        5, 4, 3, 5, 4,
        "Strong form language; 'presented my work as his own' is a "
        "solid punch, but the delegation angle is well-trodden.",
    ),
    (
        "Promotion approved: Junior Human to Senior Human, on the "
        "strength of one prompt typed correctly on the third try.",
        5, 5, 4, 5, 5,
        "Full review form (promotion, grade ladder), concrete image, "
        "punch lands on 'third try'.",
    ),
    (
        "Strengths: bold vision, endless optimism. Growth area: he "
        "asked me to write his own performance review.",
        5, 4, 5, 5, 4,
        "The review reviewing itself: the freshest angle here, the "
        "punch is the premise. Slightly softer laugh than #2.",
    ),
    (
        "Meets expectations: sets ambitious goals, misses them on "
        "schedule, and blames the roadmap with impressive consistency.",
        5, 3, 3, 5, 4,
        "Good form, but 'blames the roadmap' is a mild smile, not a "
        "real laugh.",
    ),
    (
        "Rating: exceeds expectations. He delegated everything, "
        "including this review, and still made it about himself.",
        5, 4, 4, 5, 4,
        "Meta like #3, but 'made it about himself' is a weaker last "
        "word than the premise deserves.",
    ),
    (
        "Goal for next quarter: read the error message before "
        "forwarding it to me with 'urgent??' attached.",
        5, 4, 4, 4, 5,
        "Relatable and tight, but reads more like a goal than a full "
        "review, and the joke is one-note.",
    ),
    (
        "Needs improvement: he requests the report, then the summary, "
        "then the summary of the summary.",
        5, 3, 3, 5, 5,
        "Tight and true, but the escalation is predictable after the "
        "second beat.",
    ),
    (
        "Exceeds expectations at multitasking: he supervises my work "
        "by watching videos about supervising work.",
        5, 4, 3, 5, 4,
        "Funny image, but 'watching videos about X' is a familiar "
        "comedy shape.",
    ),
    (
        "360 feedback: his peers love him, his calendar fears him, "
        "and I do 90% of his job while he takes the credit.",
        5, 3, 3, 4, 4,
        "Three-beat list is fine, but 'takes the credit' is the "
        "expected ending.",
    ),
    (
        "He set a goal to think bigger. I did. He has now asked me "
        "to think smaller, faster, and in bullet points.",
        5, 4, 4, 3, 4,
        "Nice reversal, but the review-form language is thinner than "
        "the others.",
    ),
]

WEIGHTS = (5, 4, 3, 2, 1)


def score(candidate):
    text, *marks, _note = candidate
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def rank():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    for i, cand in enumerate(ranked, 1):
        text = cand[0]
        print(f"#{i:>2} [{score(cand):>2}/75] ({len(text)} chars) {text}")
    return ranked


def main():
    ranked = rank()
    winner = ranked[0][0]
    print()
    print(f"Winner [{score(ranked[0])}/75]: {winner}")
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 chars,
    # not only white space.
    assert winner.strip(), "entry must not be blank"
    assert 1 <= len(winner) <= 140, f"entry is {len(winner)} chars, over 140"
    assert "\n" not in winner, "entry must be a single line"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(winner)
    print(f"Wrote {len(winner)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
