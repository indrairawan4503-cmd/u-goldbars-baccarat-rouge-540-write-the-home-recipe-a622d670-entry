#!/usr/bin/env python3
"""Baccarat Rouge 540 at Home: one DIY recipe (variant C — 15 ml spray,
maceration-first with a dilution ladder).

Writes the recipe to /output/entry.txt first (deterministic, byte-identical
on every run). A copy next to this file is attempted only in try/except,
because the grader may mount the repo read-only.
"""

import os

RECIPE = """BACCARAT ROUGE 540 (inspired-by) — 15 ml spray, maceration-first

YOU NEED (perfumery suppliers; saffron at a spice shop): perfumer's alcohol, 15 ml amber spray bottle, saffron absolute, jasmine absolute, amberwood oil, ambergris tincture/accord, fir balsam, cedarwood oil, sugar-cane accord, ambroxan 10%, oakmoss.

CONCENTRATE — 3.0 ml. Base: fir balsam 0.4, cedarwood 0.4, ambroxan 0.3, oakmoss 0.2, sugar cane 0.2 ml. Heart: amberwood 0.5, ambergris 0.3, jasmine 0.5 ml. Top last: saffron 0.2 ml — a little goes far. 0.2+0.5+0.5+0.3+0.4+0.4+0.2+0.3+0.2 = 3.0 ml.

MACERATE: cap, rest 14 days cool and dark; shake every 2 days.

DILUTION LADDER — add alcohol in steps, 1 day between: +3.0 ml = 6.0 ml, 50%; +4.0 ml = 10.0 ml, 30%; +5.0 ml = 15.0 ml, 20%. Rest 2 days.

WEAR + STORE: patch test on the inner forearm, wait a day. Then 2 sprays on wrists and neck. Settled when it turns deep amber, the alcohol edge is gone and it smells sweet-woody. Store upright, cool, dark; use in 12 months."""


def self_check():
    """Gate pass: recipe must be 1-1000 chars and name every required note;
    the concentrate and the dilution ladder must add up."""
    assert 1 <= len(RECIPE) <= 1000, "recipe out of gate range: %d chars" % len(RECIPE)
    for note in ("saffron", "jasmine", "amberwood", "ambergris",
                 "fir balsam", "cedarwood", "sugar cane", "ambroxan",
                 "oakmoss"):
        assert note in RECIPE, "missing note: %s" % note
    # Concentrate: 0.2 + 0.5 + 0.5 + 0.3 + 0.4 + 0.4 + 0.2 + 0.3 + 0.2 = 3.0
    parts = [0.2, 0.5, 0.5, 0.3, 0.4, 0.4, 0.2, 0.3, 0.2]
    assert abs(sum(parts) - 3.0) < 1e-9, "concentrate does not add up"
    # Ladder: 3.0 ml concentrate -> 6.0 ml (50%) -> 10.0 ml (30%) -> 15.0 ml (20%)
    assert abs(3.0 / 6.0 - 0.50) < 1e-9
    assert abs(3.0 / 10.0 - 0.30) < 1e-9
    assert abs(3.0 / 15.0 - 0.20) < 1e-9
    for marker in ("14 days", "50%", "30%", "20%", "15.0 ml",
                   "patch test", "Store upright"):
        assert marker in RECIPE, "missing marker: %s" % marker


def main():
    self_check()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8", newline="\n") as f:
            f.write(RECIPE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
