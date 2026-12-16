"""Save the oversalted soup: print a six line rescue plan."""

import os

ROWS = [
    "1. Minutes 0-3: second pot: 750ml kettle-hot water, 400g unsalted tinned tomatoes, 400g rinsed tinned beans, 300g frozen mixed vegetables. No salt.",
    "2. Minutes 3-13: simmer twin 10 minutes; add 100g small pasta at minute 5. Keep salty pot simmering, lidded.",
    "3. Minute 14: cup test, 2 tablespoons of each. Harsh? Mix 1 part salty to 2 parts twin. Balanced? Half and half.",
    "4. Minutes 15-18: combine at that ratio, simmer 2 minutes; add 2 teaspoons lemon juice, 1 tablespoon olive oil, pepper, herbs. Taste, serve.",
    "5. Cool, then freeze leftover salty soup in 250ml portions as future seasoning.",
    "Why: the unsalted twin truly dilutes salt; cup test fixes ratio before guests sit down.",
]


def assemble(rows):
    return "\n".join(rows) + "\n"



def validate(text):
    assert len(text.split()) <= 120
    assert len(text.rstrip("\n")) <= 780
    assert len(text.strip().splitlines()) == 6


def emit(text):
    print(text, end="")
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


def main():
    plan = assemble(ROWS)
    validate(plan)
    emit(plan)


if __name__ == "__main__":
    main()
