"""One line: the funniest excuse for being late.

Candidates drafted and critiqued:
1. "Sorry, my goldfish staged a hunger strike and I had to negotiate."
   Specific, but the negotiation payoff is a little soft.
2. "Sorry, I spent twenty minutes apologising to a houseplant I thought was you."
   Absurd and rude in a good way, but slightly long and convoluted.
3. "Sorry, I was early, panicked, went home, and started the morning again, worse."
   Strong self-own; less visually absurd than the animal options.
4. "Sorry, a pigeon looked at me like I owed it money, so I took the long way."
   Great deadpan image, though the detour logic needs a beat to land.
5. "Sorry, I was detained by my neighbour's toddler for questioning about dinosaurs."
   Specific and charming, but "detained" jokes are a familiar shape.
6. "Sorry, my shadow overslept and I refuse to go anywhere without it."
   Short and surreal, but more whimsical than laugh-out-loud.
7. "Sorry, I had to explain to my cat why she couldn't come, and she had follow-up questions."
   Relatable, which is also its problem: cats are the stock excuse in a new hat.
8. "Sorry, I followed a duck because it looked like it knew a shortcut, but it turned out it did not know a shortcut at all."
   Best image by far: misplaced trust, concrete animal, deadpan reversal.
   Needs tightening: a number for specificity, confidence for character,
   and the punchline saved for the very end with no repeated words.

Revision: candidate 8 compressed from 120 to 85 characters. "Very
confident" gives the duck character (and explains why anyone would follow
it), "three blocks" is the concrete cost, and the semicolon holds the
reversal — it did not know a shortcut — as a flat final punchline with
no winking. One line, understood in two seconds.
"""

LINE = "Sorry, I followed a very confident duck for three blocks; it did not know a shortcut."


def main() -> None:
    print(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
