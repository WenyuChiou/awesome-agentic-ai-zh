"""看家裡有什麼，列出晚餐要買什麼。"""
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

TODAY = "2026-10-08"

# 今晚煮番茄炒蛋，各要幾顆
RECIPE = {"番茄": 2, "蛋": 3}

# 家裡有幾顆，放到哪一天到期
FRIDGE = {
    "番茄": {"count": 2, "expires": "2026-10-12"},
    "蛋": {"count": 6, "expires": "2026-10-05"},
}


def to_buy(recipe, fridge, today):
    """回傳還要買的食材和數量。"""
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
        print("都夠了，不用買")
    for food, count in items.items():
        print(f"要買：{food} {count} 顆")
