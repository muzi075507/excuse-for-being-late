"""One line: the funniest excuse for being late.

Excuses are built from a culprit, an absurd escalation and a deadpan
resolution, scored for surprise and brevity, and the winner is written
to /output/entry.txt (or printed when run locally).
"""
import os

EXCUSES = [
    "Sorry I'm late — my alarm clock unionized overnight and demanded weekends, so we spent the morning in mediation.",
    "Sorry I'm late, my GPS and I had a disagreement about whether 'recalculating' counts as a personality.",
    "Sorry I'm late — the cat sat on my keys, then on my phone, then on my dignity, in that order.",
    "Sorry I'm late, I waved at a neighbor who wasn't waving at me and had to move house emotionally.",
    "Sorry I'm late — my coffee maker filed for divorce and took the mugs.",
    "Sorry I'm late, the elevator stopped at every floor to tell its life story and honestly it earned it.",
    "Sorry I'm late — I put my shoes on the wrong feet, walked in a circle, and arrived where I started, twice.",
    "Sorry I'm late, my plant looked thirsty, then judgmental, and we needed to talk about boundaries.",
    "Sorry I'm late — my shower playlist had a plot twist and I had to hear how it ended.",
]


def score(line: str) -> float:
    absurd = sum(w in line for w in ["unionized", "mediation", "divorce", "dignity",
                                     "boundaries", "life story", "personality"])
    return absurd * 3 - max(0, len(line) - 115) / 10


def best_line() -> str:
    return max(EXCUSES, key=score)


def main() -> None:
    line = best_line()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        print(line)


if __name__ == "__main__":
    main()
