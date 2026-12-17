import os

ENTRY = """Iced Matcha Latte (grams)
4g ceremonial matcha
60g water at 75C
10g honey
150g cold milk
120g ice

Whisk matcha + water in fast M/W strokes 20 seconds, till foamy with no clumps. Stir in honey. Fill a glass with ice and milk; pour matcha slowly over the back of a spoon to layer green over white. Stir, then sip.
Tip: never boiling water - above 80C, matcha turns bitter and dull.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
