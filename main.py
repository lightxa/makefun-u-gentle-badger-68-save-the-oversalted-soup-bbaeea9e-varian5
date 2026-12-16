"""Save the Oversalted Soup, variant 5: the unsalted twin pot."""

ENTRY = """1. Minutes 0-3: second pot: 750ml kettle-hot water, 400g unsalted tinned tomatoes, 400g rinsed tinned beans, 300g frozen mixed vegetables. No salt.
2. Minutes 3-13: simmer twin 10 minutes; add 100g small pasta at minute 5. Keep salty pot simmering, lidded.
3. Minute 14: cup test, 2 tablespoons of each. Harsh? Mix 1 part salty to 2 parts twin. Balanced? Half and half.
4. Minutes 15-18: combine at that ratio, simmer 2 minutes; add 2 teaspoons lemon juice, 1 tablespoon olive oil, pepper, herbs. Taste, serve.
5. Cool, then freeze leftover salty soup in 250ml portions as future seasoning.
Why: the unsalted twin truly dilutes salt; cup test fixes ratio before guests sit down.
"""


import os


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) <= 120, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
