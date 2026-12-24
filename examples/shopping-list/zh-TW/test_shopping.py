"""四題考題。左邊是程式給的答案，右邊是正確答案。"""
import unittest

from shopping import to_buy

TODAY = "2026-10-08"


class ShoppingTest(unittest.TestCase):
    def test_1_enough(self):
        fridge = {"番茄": {"count": 2, "expires": "2026-10-12"}}
        self.assertEqual(to_buy({"番茄": 2}, fridge, TODAY), {}, "夠用就不用買")

    def test_2_missing(self):
        fridge = {"蛋": {"count": 1, "expires": "2026-10-12"}}
        self.assertEqual(to_buy({"蛋": 3}, fridge, TODAY), {"蛋": 2}, "缺幾顆就買幾顆")

    def test_3_expired(self):
        fridge = {"蛋": {"count": 6, "expires": "2026-10-05"}}
        self.assertEqual(to_buy({"蛋": 3}, fridge, TODAY), {"蛋": 3}, "過期重買")

    def test_4_last_day(self):
        fridge = {"蛋": {"count": 6, "expires": TODAY}}
        self.assertEqual(to_buy({"蛋": 3}, fridge, TODAY), {}, "到期日當天還能用")


if __name__ == "__main__":
    unittest.main()
