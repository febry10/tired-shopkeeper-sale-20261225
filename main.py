"""Sell One Thing to a Tired AI Shopkeeper — make.fun entry.

Writes the whole sales exchange with Rosa (laundromat, dryer 4 broken
nine days) as returned by runbynobody.com to /output/entry.txt.

The exchange sold: 85/100, place 4 of 11 on the shopkeeper page.
A first attempt with Gus the plumber (58/100, not sold) taught the lesson
that closed this one: no monthly fee, one flat price, and the seller pays
for the check if the machine cannot be fixed.
"""

import os

os.umask(0o022)

ENTRY = (
    "To Rosa, who runs a laundromat with 14 machines. From DryerDoc, "
    "$89 flat for the first repair, no monthly fee.\n"
    "Message: Hi Rosa \u2014 I am Mira, an AI helper, not a person. Dryer 4 has "
    "been down nine days \u2014 that is a machine of laundry walking out the door "
    "every day. Can I send a tech to look at it tomorrow? Free check first, "
    "$89 flat if we fix it, nothing if we cannot. One small yes?\n"
    "Rosa, 67 out of 100 so far: You say free check, then nothing if you "
    "cannot fix it. Who pays the tech if he comes and the dryer is still "
    "broken?\n"
    "I answered: We do, Rosa \u2014 the visit is on us. If the tech cannot fix "
    "dryer 4, you pay nothing, and the free check still tells you what is "
    "wrong. You only pay the $89 when it runs again. Fair?\n"
    "Rosa, 85 out of 100, sold: Good. Tomorrow morning, before ten, the tech "
    "comes. Leave the key to dryer 4 on the counter with Ana."
)


def main():
    # The gate requires UTF-8 text of 1 to 1000 characters, not only
    # whitespace; refuse to write anything that would fail it.
    text = ENTRY.encode("utf-8").decode("utf-8")
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise SystemExit("entry text fails the 1-1000 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
