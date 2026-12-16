import unittest

from greet_many import greet_many


class GreetManyTests(unittest.TestCase):
    def test_preserves_order_and_duplicates(self):
        self.assertEqual(
            greet_many(["Zoe", "Ana", "Zoe"]),
            ["Hello, Zoe!", "Hello, Ana!", "Hello, Zoe!"],
        )

    def test_trims_and_skips_blanks_in_one_pass(self):
        names = (name for name in ["  Sam\t", "", " \n", " Jo Lee "])
        self.assertEqual(greet_many(names), ["Hello, Sam!", "Hello, Jo Lee!"])

    def test_empty_or_all_blank(self):
        self.assertEqual(greet_many([]), [])
        self.assertEqual(greet_many(["", " \t"]), [])
