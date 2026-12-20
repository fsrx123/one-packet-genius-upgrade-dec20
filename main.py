"""Entry for the make.fun bounty 'One Packet, One Genius Upgrade'.

Writes one sentence (at most 180 characters) naming a single real-world
upgrade for a packet of instant noodles to /output/entry.txt.
"""

import os

ENTRY = (
    "Toss the hot noodles off the heat with an egg yolk, grated Parmesan "
    "and cracked black pepper for a glossy, salty, custard-rich carbonara "
    "sauce on every strand."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # /output is unavailable (e.g. local run): fall back beside the script.
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
