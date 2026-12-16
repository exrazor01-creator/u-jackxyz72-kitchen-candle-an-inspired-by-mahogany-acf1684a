"""Kitchen candle recipe inspired by Mahogany Teakwood public notes.

Original home blend, not a proprietary formula. Pure stdlib.
Writes the entry text to /output/entry.txt (OUTPUT_DIR override for tests).
"""
import os

WAX_G = 200
# Candle-safe fragrance oils, grams: rich mahogany, black teakwood,
# dark oak, frosted lavender. Total 16 g = 8% fragrance load on wax.
FRAGRANCE_G = {"mahogany": 6, "teakwood": 5, "oak": 3, "lavender": 2}

ENTRY = (
    "Mahogany Teakwood inspired-by kitchen candle (original blend, not the "
    "proprietary formula). One 240 ml heatproof jar: 200 g soy-coconut wax "
    "plus 16 g candle-safe fragrance oil (8% load): rich mahogany 6 g, black "
    "teakwood 5 g, dark oak 3 g, frosted lavender 2 g. Centre a CD-12 cotton "
    "wick (~75 mm jar), fix it to the base, and warm the jar first. "
    "Melt the wax in a double boiler to 75 C, never over direct heat. Take it "
    "off the heat, cool to 65 C, add the fragrance and stir slowly for "
    "2 minutes so it binds without trapping air. Cool to 57 C, pour in one "
    "steady stream, tap the jar to release bubbles, and keep the wick centred "
    "while it sets undisturbed overnight. Cure 10-14 days before the first "
    "burn so the woods and lavender marry; on that first burn, let the melt "
    "pool reach the glass edge to prevent tunnelling. Safety: trim the wick "
    "to 5 mm before every "
    "lighting, burn at most 4 hours at a time on a heatproof surface, and "
    "never leave the lit candle unattended."
)


def main() -> None:
    assert sum(FRAGRANCE_G.values()) == 16
    assert sum(FRAGRANCE_G.values()) / WAX_G == 0.08
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    for note in ("mahogany", "teakwood", "dark oak", "frosted lavender"):
        assert note in ENTRY.lower(), note
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
