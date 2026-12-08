"""One Packet, One Genius Upgrade — make.fun entry.
Competition: u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8
The program writes one noodle upgrade sentence into entry.txt.
"""

from os import environ
from pathlib import Path

# A single upgrade, done properly: chili crisp bloomed in the hot
# broth so the oil carries spice into every strand.
ENTRY_TEXT = "Bloom a spoon of chili crisp in the hot broth off the heat, then swirl it through: the oil carries the spice into every strand and the bowl smells like a restaurant.\n"


# Fixed text only: the output never changes between runs.

def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
