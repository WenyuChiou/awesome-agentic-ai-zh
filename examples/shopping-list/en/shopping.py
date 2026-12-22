"""Look at what is in the fridge and list what to buy for dinner."""
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

TODAY = "2026-10-08"

# Tomato and egg stir-fry tonight: how many of each
RECIPE = {"tomato": 2, "egg": 3}

# How many are in the fridge, and the date they expire
FRIDGE = {
    "tomato": {"count": 2, "expires": "2026-10-12"},
    "egg": {"count": 6, "expires": "2026-10-05"},
}


def to_buy(recipe, fridge, today):
    """Return the food that is still missing and how many to buy."""
    result = {}
    for food, need in recipe.items():
        have = 0
        if food in fridge:
            have = fridge[food]["count"]
        if have < need:
            result[food] = need - have
    return result


if __name__ == "__main__":
    items = to_buy(RECIPE, FRIDGE, TODAY)
    if not items:
        print("You have enough. Nothing to buy.")
    for food, count in items.items():
        print(f"Buy: {food} x {count}")
