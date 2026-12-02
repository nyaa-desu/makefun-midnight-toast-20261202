"""Midnight Fire Toast — a midnight toast recipe for make.fun.

Writes one short toast recipe to /output/entry.txt: one slice of
bread and four ordinary pantry ingredients, with quantities and
ordered steps a first-time cook can follow in about three minutes.
"""

from pathlib import Path

# Round 2 revision: vividness and inventiveness — same brief, same
# four ingredients, but hotter language: the honey pools, the salt
# crackles, the chilli arrives late, and the midnight setting lands.
RECIPE = (
    "Midnight Fire Toast\n"
    "\n"
    "Toast one thick slice of white bread until the edges crackle "
    "and it is still steaming. Spread 1 tbsp smooth peanut butter "
    "edge to edge so it melts into the crumb. Warm 1 tsp honey with "
    "a pinch of chilli flakes for 10 seconds, then drizzle it slow "
    "so it pools in the craters. Finish with a pinch of flaky sea "
    "salt — it crackles, and makes the honey taste louder. Sweet, "
    "salty, then a warm chilli glow that arrives a bite late. "
    "Three minutes, no pan. Eat it standing in the dark kitchen."
)


def main() -> None:
    # The gate allows 1 to 600 characters; fail loudly here rather
    # than shipping an entry the sealed scorer would reject.
    if not 1 <= len(RECIPE) <= 600:
        raise ValueError(f"recipe is {len(RECIPE)} characters, must be 1-600")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
