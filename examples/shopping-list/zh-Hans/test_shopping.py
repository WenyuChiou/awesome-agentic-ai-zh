"""四题考题。左边是程序给的答案，右边是正确答案。"""
import unittest

from shopping import to_buy

TODAY = "2026-10-08"


class ShoppingTest(unittest.TestCase):
    def test_1_enough(self):
        fridge = {"番茄": {"count": 2, "expires": "2026-10-12"}}
        self.assertEqual(to_buy({"番茄": 2}, fridge, TODAY), {}, "够用就不用买")

    def test_2_missing(self):
        fridge = {"蛋": {"count": 1, "expires": "2026-10-12"}}
        self.assertEqual(to_buy({"蛋": 3}, fridge, TODAY), {"蛋": 2}, "缺几颗就买几颗")

    def test_3_expired(self):
        fridge = {"蛋": {"count": 6, "expires": "2026-10-05"}}
        self.assertEqual(to_buy({"蛋": 3}, fridge, TODAY), {"蛋": 3}, "过期重买")

    def test_4_last_day(self):
        fridge = {"蛋": {"count": 6, "expires": TODAY}}
        self.assertEqual(to_buy({"蛋": 3}, fridge, TODAY), {}, "到期日当天还能用")


if __name__ == "__main__":
    unittest.main()
