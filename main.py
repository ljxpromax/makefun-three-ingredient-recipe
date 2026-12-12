"""Write the one-line recipe entry for the make.fun bounty."""

import os


def build_entry() -> str:
    """Assemble the recipe line from its ingredient and trick segments."""
    ingredients = "Eggs, miso, and butter: "
    method = "soft-scramble the eggs, "
    trick = "fold in miso browned butter at the very end, "
    payoff = "and breakfast tastes like a $40 tasting menu."
    return ingredients + method + trick + payoff


def validate_entry(entry: str) -> str:
    """Check the gate rules: one non-empty line of at most 160 characters."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > 160:
        raise ValueError(f"entry is {len(entry)} characters, over the 160 limit")
    for ingredient in ("Eggs", "miso", "butter"):
        if ingredient not in entry:
            raise ValueError(f"entry must name {ingredient}")
    return entry


def main() -> None:
    entry = validate_entry(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
