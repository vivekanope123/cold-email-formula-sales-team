"""Cold email formula any sales team can send.

Gate: /output/entry.txt, UTF-8, 1 to 1000 characters.
Judge order: relevance, subject strength, opener personalization,
call-to-action clarity, follow-up usefulness, works for any product.
Copy-paste ready: fill the bracketed blanks and send.
"""

import os

ENTRY = """SUBJECT (pick one):
1. [FirstName], quick idea for [Company]'s [pain point]
2. How [similar company] fixed [pain point] in [timeframe]
3. Worth a look, [FirstName]?

OPENER (one true, specific line):
Saw [trigger: your new hire / launch / post about X] — congrats. Teams at that stage usually hit [pain point] next.

BODY:
We help [role] at [company type] [outcome] without [usual cost/hassle]. [Similar company] went from [before] to [after] in [timeframe] with [product]. No rip-and-replace: it plugs into [tool they already use], first [result] in week one.

CALL TO ACTION (one ask, easy yes):
Open to 15 minutes Tuesday or Thursday? I will bring the [similar company] numbers and a plan for [Company] — if it is not relevant, I will close the loop.

[Your name], [title] · [proof: customers / rating]

FOLLOW-UP (day 3, same thread):
Floating this up, [FirstName] — want the 2-minute breakdown of how [similar company] did it, or is [pain point] handled? Either answer helps."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"{len(ENTRY)} characters")
    print(ENTRY)


if __name__ == "__main__":
    main()
