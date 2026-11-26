# One Line, No Deadline Met -- entry builder
# Writes one single-line missed-deadline excuse joke to /output/entry.txt.
#
# Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. Only a valid entry goes before the judge.
#
# Judge criteria, most important first (from RULES.txt, in order):
#   1. Is a one-line joke that gives an excuse for missing a deadline, and
#      loses to any one-line excuse for a missed deadline.
#   2. Finds the funny: the excuse is a real joke with a turn or a surprise,
#      not a plain apology or a list of reasons.
#   3. Fits the one-line form: a single sentence that reads cleanly aloud
#      and lands its punch at the end.
#   4. Sounds like something a person would actually say when cornered,
#      exaggerated just enough to be funny.
#   5. Is fresh: an angle not heard a hundred times, not a stock
#      dog-ate-it retread.
# Length for its own sake does not count.
#
# Candidate drafts (my own), scored 0-5 per criterion in order 1-5:
#
#   A. "Sorry I'm late, my alarm didn't go off and traffic was terrible."
#      1:3 2:0 3:3 4:4 5:0 -- plain apology + list of stock reasons; no turn.
#   B. "I finished it yesterday, but my computer updated itself and ate the file."
#      1:4 2:2 3:4 4:4 5:1 -- clear excuse, mild personification, but the
#      tech-ate-it angle is a stock retread.
#   C. "I thought EOD meant end of day, not end of deadline, so I paced myself accordingly."
#      1:4 2:3 3:3 4:3 5:3 -- wordplay turn, but "paced myself accordingly"
#      reads flat aloud and the punch is diffuse.
#   D. "I missed the deadline because I spent the last hour writing a really good excuse instead of finishing the work."
#      1:5 2:5 3:4 4:5 5:5 -- meta turn: the excuse explains itself; sounds
#      like a cornered admission; angle is fresh, not a stock retread.
#   E. "The deadline moved and nobody told me, so technically I'm early for the next one."
#      1:4 2:3 3:4 4:3 5:3 -- deflective and neat, but blames an unnamed
#      mover; less like something said when cornered.
#
# Winner: D. It is the only candidate that is strong on criterion 2 (a real
# turn: effort went into the excuse, not the work) while staying explicit on
# criterion 1 (names the missed deadline) and fresh on criterion 5.
#
# Revision log (winner D, refined in steps):
#   v0: D as drafted above -- "I missed the deadline because I spent the
#       last hour writing a really good excuse instead of finishing the work."
#   v1: "I would have met the deadline, but I spent the last hour polishing
#       this excuse instead of finishing the work."
#       Reason (criteria 3 + 4): "I would have met the deadline, but..."
#       reads more cleanly aloud as one breath and sounds like a cornered
#       person opening with a near-miss before confessing; "polishing this
#       excuse" is a more vivid verb than "writing a really good excuse",
#       and the punch "instead of finishing the work" still lands last.
#   v2 final (this version): "I would have met the deadline, but I spent
#       the last hour making this excuse sound professional instead of
#       finishing the work."
#       Reason (criteria 2 + 5, holding 3): "making this excuse sound
#       professional" replaces the generic "polishing" with a specific,
#       recognisable workplace behaviour -- burnishing the wording of an
#       apology -- which sharpens the turn (a professional-sounding excuse
#       delivered in place of finished work) and makes the angle fresher;
#       the sentence still reads cleanly aloud and the punch "instead of
#       finishing the work" still lands at the very end.

import os

ENTRY_LINE = "I would have met the deadline, but I spent the last hour making this excuse sound professional instead of finishing the work."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
