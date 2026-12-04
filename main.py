"""Indonesia in One Line — make.fun entry.

Candidate lines (each with a one-line reason):

1. "Stand on a black-sand beach at dawn, salt on your lips, gamelan
   drifting from the temple behind you, a plate of nasi goreng still
   steaming in your hands — that's Indonesia, and your flight leaves
   tonight."
   Reason: three senses in one place (salt, gamelan, nasi goreng) plus a
   booking nudge at the end.

2. "Watch the sun rise over Borobudur's stone stupas as mist lifts off
   the jungle, then eat rendang so rich it ruins every other curry
   for life."
   Reason: iconic sight plus a bold taste claim, but the two halves feel
   like two separate postcards.

3. "In Raja Ampat the water is so clear you can count the fish from the
   boat before you even get wet — Indonesia doesn't do postcards, it
   does that."
   Reason: vivid and fresh, but snorkeling alone is narrower than the
   brief's beaches, mountains, food, culture and people.

4. "Climb a volcano before breakfast, swim with manta rays by lunch,
   and eat satay smoke-straight off the grill for dinner — Indonesia
   packs a lifetime into one day."
   Reason: energetic and concrete, but the list structure reads a little
   like a slogan.

Chosen line: candidate 1 (204 characters).
Why it wins on the judge brief: it is plainly a line promoting Indonesia
through a beach, its culture (gamelan, temple) and its food (nasi
goreng); it gives the reader concrete things to stand in, hear and
taste rather than adjectives; it ends by telling the reader their flight
leaves tonight, so the urge to book is the last thing felt; it says a
lot in few words with no filler; and the salt-on-the-lips, gamelan-from-
the-temple details sound like someone who has actually stood there,
not a travel-advert phrase.
"""

import os
import stat

ENTRY = (
    "Stand on a black-sand beach at dawn, salt on your lips, gamelan "
    "drifting from the temple behind you, a plate of nasi goreng still "
    "steaming in your hands — that's Indonesia, and your flight leaves "
    "tonight."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
