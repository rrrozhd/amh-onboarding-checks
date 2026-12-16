import unittest

from greet_many import greet_many


class GreetManyTests(unittest.TestCase):
    def test_generator_preserves_order_and_duplicates(self):
        names = (name for name in [" Zoe ", "", "Ada Lovelace\n", " \t", "Zoe"])
        self.assertEqual(
            greet_many(names),
            ["Hello, Zoe!", "Hello, Ada Lovelace!", "Hello, Zoe!"],
        )

    def test_empty_input(self):
        self.assertEqual(greet_many([]), [])

    def test_only_blanks(self):
        self.assertEqual(greet_many(["", "  ", "\t\n"]), [])
