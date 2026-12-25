import os

TITLE = "Kitchen Santal inspired-by, 100 g at 15%"
TOP = "Top (0.70 g): cardamom 10% in DPG 0.50; violet leaf 10% 0.20."
HEART = ("Heart (3.80 g): alpha-ionone 1.40; orris butter 10% 0.60; "
         "Iso E Super 1.50; cypriol oil 10% 0.30.")
BASE = ("Base (10.50 g): Polysantol 2.60; sandalwood 1.20; Atlas cedar 1.10; Suederal LT 0.90; "
        "Cashmeran 1.30; ambroxan 10% 1.40; ethylene brassylate 2.00.")
SUM = "Concentrate = 15.00 g; potent materials at 10%."
METHOD = ("Weigh base, heart, top in amber glass; warm 35-40 C 10 min, swirl clear. Rest 7 days, add 85.00 g "
          "perfumer's alcohol, macerate 3-4 weeks 18-22 C dark, shake daily week 1; blotter weeks 2, 4.")
FIX = ("Fixes: cloudy, chill 4 C 24 h, filter. Too smoky/leathery: cut cypriol 10% + Suederal 0.10 g each into "
       "brassylate next batch. Too powdery: alpha-ionone -0.20 g into Iso E Super. Thin: +2 weeks maceration.")
SAFETY = ("Safety: check each material vs its IFRA fine-fragrance limit; patch-test inner elbow 24-48 h, stop if "
          "irritated. Flammable; avoid eyes/children/broken skin. Original inspired-by study, unaffiliated.")

PARTS = [TITLE, TOP, HEART, BASE, SUM, METHOD, FIX, SAFETY]
ENTRY = "\n".join(PARTS) + "\n"
assert 1 <= len(ENTRY) - 1 <= 1000, len(ENTRY)
assert abs(0.70 + 3.80 + 10.50 - 15.00) < 1e-9
assert abs(15.00 + 85.00 - 100.00) < 1e-9


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
