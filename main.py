"""Monologue of a Villain Who Is Done.

Writes one tired villain's last speech (at most 500 characters)
to entry.txt in the output directory.
"""

import os

ENTRY = (
    "Right. The speech. Behold, hero, my\u2014 sorry, lost the index card. "
    "Something about ashes, probably. Thirty years I've done this. "
    "My knee clicks louder than the doomsday clock. My evil laugh "
    "runs on lozenges now. The henchmen have a group chat I'm not in. "
    "Take the fortress. Take the laser. Take the cape \u2014 it's "
    "dry-clean only and I'm done paying for it. One last thing, "
    "since you're already untied: that wasn't a monologue. "
    "It was a delay. And the timer was shorter than my material."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
