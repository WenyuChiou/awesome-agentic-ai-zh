"""看家里有什么，列出晚餐要买什么。"""
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

TODAY = "2026-10-08"

# 今晚煮番茄炒蛋，各要几颗
RECIPE = {"番茄": 2, "蛋": 3}

# 家里有几颗，放到哪一天到期
FRIDGE = {
    "番茄": {"count": 2, "expires": "2026-10-12"},
    "蛋": {"count": 6, "expires": "2026-10-05"},
}


def to_buy(recipe, fridge, today):
    """返回还要买的食材和数量。"""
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
        print("都够了，不用买")
    for food, count in items.items():
        print(f"要买：{food} {count} 颗")
