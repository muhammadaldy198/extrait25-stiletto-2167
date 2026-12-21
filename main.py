"""Emit the twenty-five percent Good Girl-inspired extrait for the grader."""

import os

RECIPE = """Good Girl-inspired extrait, split-heart: 100g batch, dark floral-gourmand that wears 12 hours.
Cosmetic fragrance oils, these notes only. Top: almond 4g, coffee 2g. Heart: tuberose 6g, jasmine sambac 4g. Base: tonka bean 4g, cacao 2g, vanilla 3g. Perfumer's alcohol 75g (25% aromatics).
1. Weigh base and half the heart into a clean glass bottle; roll 1 minute, rest dark 14 days so tuberose binds to tonka-cacao.
2. Add the remaining heart and the top last, pour alcohol slowly, cap, roll until clear.
3. Cure 14 more days dark and cool. Paper-test day 14 and day 28: coffee bites, wait; florals vanish, next batch move 1g vanilla to tuberose.
4. Patch test: 1 spray inner elbow, wait 24 hours; stop if red or itchy. Flammable: keep from flame, eyes and children; external use only.
Label with the date made; discard if cloudy or sharp. One spray, do not rub: almond-coffee, tuberose-jasmine, tonka-cacao-vanilla drydown. Store upright, cool and dark, away from radiators and bathroom steam."""
TARGET = "/output/entry.txt"


def emit():
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as stream:
        stream.write(RECIPE + "\n")


if __name__ == "__main__":
    emit()
