"""Cold brew concentrate recipe entry.

Writes one short, repeatable recipe (at most 180 characters)
to entry.txt in the output directory.

The 1:6 steep makes a true concentrate; serving it at
1:1.5 with water over ice lands near a balanced 1:15 cup
once the ice melts a little.
"""

import os


def recipe():
    parts = [
        "100g coffee (sea-salt grind) + 600g cold water (1:6) in a jar.",
        "Stir, cover, steep 14h, room temp.",
        "Paper-filter; don't squeeze grounds (bitter!).",
        "Serve 1:1.5 with water over ice.",
    ]
    return " ".join(parts)


def main():
    text = recipe()
    assert 1 <= len(text) <= 180, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
