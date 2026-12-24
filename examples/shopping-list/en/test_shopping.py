"""Four questions. Left: the program's answer. Right: the correct answer."""
import unittest

from shopping import to_buy

TODAY = "2026-10-08"


class ShoppingTest(unittest.TestCase):
    def test_1_enough(self):
        fridge = {"tomato": {"count": 2, "expires": "2026-10-12"}}
        self.assertEqual(to_buy({"tomato": 2}, fridge, TODAY), {}, "Enough at home, so buy nothing")

    def test_2_missing(self):
        fridge = {"egg": {"count": 1, "expires": "2026-10-12"}}
        self.assertEqual(to_buy({"egg": 3}, fridge, TODAY), {"egg": 2}, "Buy only what is missing")

    def test_3_expired(self):
        fridge = {"egg": {"count": 6, "expires": "2026-10-05"}}
        self.assertEqual(to_buy({"egg": 3}, fridge, TODAY), {"egg": 3}, "Expired, so buy again")

    def test_4_last_day(self):
        fridge = {"egg": {"count": 6, "expires": TODAY}}
        self.assertEqual(to_buy({"egg": 3}, fridge, TODAY), {}, "Still fine on the last day")


if __name__ == "__main__":
    unittest.main()
