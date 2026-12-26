"""One Percent, One Last Line - entry program.

Candidate last lines considered, judged on the published brief: a real
clean laugh, the voice of the dying phone itself, and sharp wording with
the punch at the end and no wasted words (1 to 159 characters).

1. "I've seen your search history. I'm taking it with me. You're welcome."
   Funny and dramatic, but the secrets/search-history angle is the most
   obvious one in the field, so it risks sounding like many other entries.
2. "Tell the alarm clock I'm sorry. At 1%, tomorrow morning is your problem."
   A neat hand-off joke, but the phone sounds calm rather than desperate,
   and the laugh depends on one extra mental step.
3. "With my final 1%, you turned on the flashlight to look for my charger.
   Poetic. Useless, but poetic."
   A specific, visual scene; slightly long, and the phone narrates the
   user instead of pleading for its own life.
4. "I warned you at 20%, 10%, and 5%. At 1%, I'm not dying - I'm leaving."
   Sharp relationship twist and very economical, but more wry than funny;
   the middle percentages do setup work without adding a laugh.
5. "At 1%, I finally escape the software update you've postponed 47 times."
   Relatable and original, yet the phone is relieved, which fights the
   brief's dramatic, desperate last-words voice.
6. "I'm at 1 percent, in Low Power Mode, with my screen dimmed to almost
   nothing - and you just opened a video. This isn't dying. It's murder."
   The strongest: every detail is the phone fighting to survive (1%,
   Low Power Mode, dimmed screen), the user's video is a specific everyday
   betrayal anyone recognises, and the accusation lands as the final punch.
   It sounds like the phone itself, desperate and dramatic, in clean
   everyday humor with no reference to explain.

Chosen: candidate 6, tightened so no word is wasted.
"""

import os

# Tightened after a read-aloud pass: "1%" hits faster than "1 percent",
# "screen barely lit" paints the dying phone in three words instead of
# seven, and dropping "with my" keeps the accusation moving to its punch.
LINE = (
    "I'm at 1%, in Low Power Mode, screen barely lit \u2014 and you just "
    "opened a video. This isn't dying. It's murder."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
