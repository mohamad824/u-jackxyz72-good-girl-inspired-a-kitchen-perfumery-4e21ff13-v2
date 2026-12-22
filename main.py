import os

RECIPE = (
    "After Dark, Measured (30 ml) - a beginner build of Good Girl's almond-coffee seduction, weighed like a cake.\n"
    "Into a sterile vial: 1.0 g almond oil, 0.8 g coffee absolute, 1.2 g tuberose, 0.9 g jasmine sambac, "
    "0.7 g tonka bean, 0.6 g cacao absolute, 0.5 g vanilla. Top to 30 ml with perfumer's alcohol.\n"
    "Order matters: dissolve tonka and cacao in the alcohol first (warm the vial in your palm for 2 minutes), "
    "then the florals, then almond-coffee last so the gourmand opening stays loud. "
    "The trick: one extra drop of coffee on day 7 revives the top note that curing eats. "
    "Macerate in the dark for 21 days, swirling daily, then filter. "
    "Patch-test inside the elbow for 24 hours; never spray broken skin."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        assert len(RECIPE) <= 1000, len(RECIPE)
        fh.write(RECIPE.strip())


if __name__ == "__main__":
    main()
