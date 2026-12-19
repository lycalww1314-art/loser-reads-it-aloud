"""One reply that ends a heated group chat.

Candidates judged on: does it actually stop people typing, is it
funny on first read, has everyone lived this exact thread, and is
the angle fresh rather than the stock moves (snack rulings, court
adjournments, next-typer-hosts-dinner)?
"""

CANDIDATES = [
    # A real threat, but adding a parent is a familiar move and the
    # laugh depends on who Mom is in your family.
    "I'm adding Mom. She has seen the screenshots and has "
    "questions for all of us.",
    # The slideshow visual is fun, yet it only embarrasses people
    # later; nothing stops the next message right now.
    "Quick heads-up: I'm screenshotting this for the wedding "
    "slideshow, so whoever's wrong, smile.",
    # A clean rule, but it invites one more round of sentences,
    # which is the opposite of ending the argument.
    "Everyone state your point in one sentence. Whoever needs a "
    "second sentence loses.",
    # Strongest mechanism: continuing now risks a public performance
    # of your own worst messages, in everyone's voices, at dinner.
    # Nobody wants to add lines to a script they may have to act out.
    # Revision: "including their own" is the sting — the loser must
    # also impersonate themselves at their least reasonable, so every
    # new message is material they are writing against themselves.
    "Careful — the loser reads this whole thread aloud at Sunday "
    "dinner, doing everyone's voices, including their own.",
]


def main() -> None:
    line = CANDIDATES[-1]
    assert 1 <= len(line) <= 280
    assert len(line.split()) <= 25
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
