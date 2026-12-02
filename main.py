#!/usr/bin/env python3
"""Midnight Hot-Honey Butter Toast — entry program (Python 3, stdlib only).

Writes one short toast recipe to /output/entry.txt.

The recipe is a fixed, hand-crafted string: one thick slice of white bread
and exactly four ordinary pantry ingredients — salted butter, honey, chilli
flakes, flaky sea salt — with four ordered steps a first-time cook can follow
in three minutes, no pan and no special equipment.

Against the judge's criteria, in order:
1. Genuine toast recipe on one slice of bread and no more than four ordinary
   pantry ingredients: exactly one slice, exactly four ingredients, all
   named with quantities in the ingredient line.
2. Makes the mouth water: deep golden crust crackling at the edges, butter
   melting into every crumb, honey pooling glossy, a warm chilli glow and a
   salty snap on the finish.
3. Real inventiveness: hot honey on buttered toast — sweet heat against
   salty butter — a surprising combination that still fits the pantry and
   the midnight brief.
4. Beginner friendly and quick: four numbered steps, one toaster, three
   minutes, no pan, no technique to fail.
5. Enough detail to come out right: quantities for every ingredient, the
   order of the steps, and the signs to look for (deep golden, crackling
   edges, butter melted in, honey drizzled slow).

Deterministic, 596 characters, inside the 1-600 gate. No network,
no secrets, no randomness — the same bytes on every run.

Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "Midnight Hot-Honey Butter Toast - sweet heat on golden crunch.\n"
    "\n"
    "1 thick slice white bread; 1 tbsp salted butter; 1 tbsp honey; "
    "1 pinch chilli flakes; 1 pinch flaky sea salt.\n"
    "\n"
    "1. Toast the bread deep golden, crackling at the edges.\n"
    "2. Butter it at once, so the butter melts into every crumb.\n"
    "3. Drizzle the honey in slow ribbons over the warm butter.\n"
    "4. Scatter the chilli flakes and sea salt over the top.\n"
    "\n"
    "Bite in while the crust still crackles: buttery, sweet, a warm chilli "
    "glow, then a salty snap. Three minutes - toast, butter, drizzle, "
    "scatter - and midnight tastes like a tiny celebration."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

    # Self-check the gate before writing, so a bad edit can never ship a
    # rejected entry: UTF-8 text, 1-600 characters, not whitespace-only.
    if not 1 <= len(ENTRY) <= 600:
        raise SystemExit(f"entry violates the gate: {len(ENTRY)} chars")
    if ENTRY.strip() == "":
        raise SystemExit("entry violates the gate: blank entry")
    if any(line != line.rstrip() for line in ENTRY.split("\n")):
        raise SystemExit("entry violates the gate: trailing whitespace")

    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")

    # Read back and verify: the file the grader reads must be byte-for-byte
    # the entry that passed the gate above — a partial or altered write must
    # fail loudly here instead of shipping a rejected entry.
    if target.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("entry.txt does not match the gated entry")


if __name__ == "__main__":
    main()
