"""Self-Incriminating Bug Lines entry (round 3 rewrite).

Writes one funny subject line for a software bug report in which the
reporter is obviously the one at fault, to /output/entry.txt.

Why the round-1 line lost (rank 1771/4291) and what changed:
The old line -- "Calendar app cancelled my wedding after I declined
the invite to look busy" -- had a broken causal chain. Declining an
invitation does not cancel a wedding, so the reader has to repair the
logic before laughing, and the motive "to look busy" is vanity the
reader must decode rather than a blunder they can see. The judge
brief punishes exactly that: the blunder must be unmistakable from
the line alone, with no explaining, and the turn must arrive on the
last few words. This rewrite keeps the same skeleton (app did X
after I did Y) but makes Y a single concrete act whose consequence
is automatic, and lands the paradox in the final three words.

Candidate pool (24+), each scored against the judge brief in order:
(1) bug-report subject, reporter to blame; (2) laugh for an ordinary
reader, situational not tech; (3) blunder unmistakable alone;
(4) one breath, turn on the last words; (5) concrete and fresh.

 1. Bank app froze my card after I reported it stolen while holding it
 2. Password manager locked me out after I stored its password inside it
 3. Health app says I gained 40 pounds after I weighed myself holding the dog
 4. Dating app matched me with my wife after I set it to hide me from her
 5. Food app ordered 40 pizzas after I handed my unlocked phone to my toddler
 6. Budgeting app says I'm broke after I paid for it with the rent money
 7. Doorbell app reported me stealing my own package after I forgot I ordered it
 8. Photo app deleted all my photos after I tapped Delete All to see if it would ask twice
 9. Smart lock won't let me in after I changed the code and forgot to tell myself
10. Calendar spoiled my wife's surprise party after I invited her to keep it secret
11. Email sent my resignation after I scheduled it for Monday as motivation
12. Meditation app gave me anxiety after I set 47 daily reminders to relax
13. Game deleted my save after I pressed New Game to see the intro again
14. Streaming app cancelled my account after I cancelled it to get a discount
15. Maps says I'm lost after I ignored every turn to prove I knew a shortcut
16. Phone locked me out after I changed my passcode to something I'd never guess
17. Notes app lost my passwords after I deleted the note titled Passwords
18. Shopping app bought me a boat after I fell asleep with my thumb on Buy Now
19. Auction app sold my car for a dollar after I set the starting bid to a dollar for attention
20. Alarm failed to wake me after I set it for PM so I could sleep in
21. App charged me twice after I paid twice to make sure the first one went through
22. Fitness app thinks I died after I left my watch in a drawer for a month
23. Bank app declined my card after I froze it to stop myself spending
24. App muted my boss, then I missed the meeting where he unmuted me
25. Weather app ruined my picnic after I ignored the rain warning because the sky looked fine
26. Calendar app cancelled my wedding after I declined the invite to look busy (old entry)

Pairwise notes against the old entry (#26) and the finalists:
- #26 loses to almost everything above on criterion 3: declining an
  invite visibly does not cancel a wedding, so the blunder needs
  repair work; every finalist's consequence follows automatically.
- #2 (password inside itself) is the tightest logic loop, but it is
  a tech in-joke first and a situation second, so it loses on
  criterion 2 to lines any reader has lived.
- #3 (dog on the scale) is the most visual, but the app is merely
  reporting a true total; the complaint reads weaker as a bug
  subject than an app that took an irreversible action (#1, #5, #8).
- #4 (matched with my wife) gets a big laugh, but the app arguably
  failed at hiding him, which muddies criterion 1/3: part of the
  blame slides back onto the software.
- #5 (toddler pizzas) is concrete and fresh, yet "40" needs the
  reader to imagine repeated tapping; #1 needs no imagination.
- #1 wins: a bank freezing a card reported stolen is the one
  automatic, irreversible consequence every reader knows; the
  reporter's act is a single concrete blunder; and the last three
  words, "while holding it", retroactively make the report absurd.
  No tech knowledge, no motive to decode, no second sentence.
"""

import os

# The winning line: subject-line complaint first, self-incrimination
# in the subordinate clause, paradox on the final three words.
LINE = "Bank app froze my card after I reported it stolen while holding it"


def entry_text() -> str:
    """Return the single subject line, with no trailing explanation."""
    return LINE


def validate(text: str) -> None:
    """Check the line against the gate and the judge brief.

    Gate: UTF-8 text of 1 to 200 characters, not only white space.
    Brief: one subject line (no newline, no second sentence), one
    breath (a short word count), the complaint naming the software
    first, the reporter's own act in the subordinate clause, and
    the turn -- "while holding it" -- on the final three words so
    nothing after the punchline dilutes it.
    """
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry is one subject line"
    assert text.count(".") == 0, "no second sentence, no full stop"
    assert len(text.split()) <= 16, "must read in one breath"
    assert text.startswith("Bank app"), "complaint names the software"
    assert "after I reported" in text, "reporter's own act is explicit"
    assert text.endswith("while holding it"), "turn lands last"


def main() -> None:
    """Write the entry text where the gate scorer expects it.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    white space. The line is well inside that bound, is written with
    no trailing newline so its byte size stays minimal for the
    smaller-text tie-break, and the output directory is created if
    the sandbox has not made it yet.
    """
    text = entry_text()
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
