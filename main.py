"""Write the Mahogany Teakwood inspired-by candle recipe (e2) to /output/entry.txt."""

import os

ENTRY = """Mahogany Teakwood kitchen candle, inspired-by (300 ml jar, 80 mm)
My own blend from the public notes of Bath & Body Works Mahogany Teakwood, not its proprietary formula.
Weigh: 210 g soy container wax; 21 g fragrance (10% load): 8 g rich mahogany, 6 g black teakwood, 4 g dark oak, 3 g frosted lavender; one ECO 16 wick. Fill: 231 g.
Mahogany leads warm and polished, teakwood is the dry dark wood under it, oak deepens the base, lavender stays smallest: a cool lift, never floral.
1. Warm the clean jar, stick the wick dead centre, brace it upright.
2. Melt the wax in a double boiler to 70°C. Never direct heat.
3. Off the heat, cool to 65°C, add all 21 g fragrance, stir gently 2 minutes.
4. At 57°C pour slowly down the wall. Tap out bubbles, recentre the wick, rest 24 hours.
5. Cure 14 days. Trim wick to 5 mm; first burn 3 hours to a full melt pool, later burns 4 hours max.
Safety: burn on a heatproof surface away from stove drafts, never unattended; stop for good at 10 mm of wax left."""


def main() -> None:
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert len(ENTRY) <= 1000, f"entry is {len(ENTRY)} characters, over the 1000 limit"
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
