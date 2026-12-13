#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one home recipe line to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, deterministic, no network.

Candidates drafted and self-judged on the published brief
(mouth-watering first, then humour, then a specific doable trick):
- sambal terasi charred till the kitchen coughs: funny and
  specific, but shrimp paste reads polarising before appetising.
- perkedel kentang, potatoes fried not boiled, chilled before
  frying: crisp/buttery contrast, but the dish needs explaining.
- mashed potatoes with three deliberate lumps: warm joke, yet
  the trick is more charm than cooking.
- banana bread from embarrassingly black bananas: specific and
  moist-sounding, humour gentler, home signal weaker.
- tomato-egg stir-fry, tomatoes salted till they slump: jammy
  and glossy, but the laugh barely lands.
Winner below (198 characters): a named home dish, a doable
three-step trick in cooking order (cold rice, paste fried till
its oil blushes red, kecap manis last to caramelise on the wok),
sensory payoff (smoky-sweet, crackling edges, runny egg), and a
small true joke at the end — spoons really do fight for the
crispy bits. Revised once after a first full draft: an earlier
version spent characters on "steaming" and "the crispy bits";
cutting both kept the wok-caramel trick, the texture contrast
and the spoon joke inside the 200-character gate.
"""

import os

ENTRY = (
    "Nasi goreng kampung: cold rice, chili-shallot paste fried "
    "till its oil blushes red, kecap manis last to caramelise on "
    "the wok — smoky-sweet, crackling edges, runny egg; spoons "
    "fight for crispy bits."
)


def check(line):
    """Gate: UTF-8 text, 1-200 characters, one line, non-blank."""
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip() or line != line.strip():
        raise ValueError("entry must be non-blank, unpadded")
    line.encode("utf-8")


def main():
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
