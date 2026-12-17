import os

ENTRY = """Kitchen Perfumery: Lavender-Vanilla Freedom (original, unaffiliated)
One ~30 ml bottle; all weights in grams:
Top: lavender oil 0.6 g, mandarin oil 0.5 g, blackcurrant bud 0.2 g, petitgrain oil 0.3 g.
Heart: lavender oil 0.6 g, orange blossom 0.4 g, jasmine absolute 0.3 g.
Base: musk accord 0.5 g, vanilla absolute 0.6 g, cedarwood oil 0.4 g, ambergris accord 0.3 g.
Perfumer's alcohol 21.3 g.
Steps: 1) Weigh base into a clean bottle, swirl. 2) Add heart, swirl. 3) Add top, swirl. 4) Add alcohol slowly, cap, shake 30 seconds. 5) Macerate cool/dark 14 days, shake daily; rest 2 days, then use.
Safety: Patch-test a drop on inner elbow, wait 24 hours; stop if irritation. Keep from eyes/flame.
Inspired by Libre's public notes only; not its formula."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
