#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe (make.fun entry).

Writes one short DIY inspired-by recipe to /output/entry.txt.
The formula is an original blend built from the public notes only
(saffron/jasmine top, amberwood/ambergris heart, fir balsam, cedar,
sugar cane, ambroxan, oakmoss base) - not a copy of the commercial formula.
"""

import os

ENTRY = """Baccarat Rouge 540 - Home Recipe (inspired-by, not the commercial formula)

YOU NEED (perfumery supplier): saffron absolute, jasmine sambac absolute, amberwood (cedramber), ambroxan 10%, ambergris tincture 3% (or ambrette seed), fir balsam absolute, cedarwood oil, ethyl maltol 10% (sugar cane), oakmoss absolute 0.1%, perfumer's alcohol, amber bottle, pipettes.

BLEND, base to top: oakmoss 1 drop, fir balsam 4 drops, cedarwood 5 drops; amberwood 6 drops, ambroxan 5 drops, ambergris 3 drops; saffron 3 drops, jasmine 4 drops; ethyl maltol 3 drops. 34 drops, about 1.7 ml concentrate - swirl gently.

DILUTE to 10 ml with perfumer's alcohol (about 17%, eau de parfum strength). Cap, shake.

MACERATE 4 weeks in a cool dark cupboard, shaking weekly. Ready when the saffron edge softens and the warm amber heart comes forward on a strip.

WEAR & STORE: patch-test first; 1-2 sprays on pulse points. Keep oakmoss to 1 drop (IFRA limits it). Store upright, cool, dark; use within 12 months."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check: the gate is 1-1000 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is blank"
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
