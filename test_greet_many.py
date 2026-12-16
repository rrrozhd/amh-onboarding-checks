import unittest
from unittest import mock

import greetings
from greet_many import greet_many


class GreetManyTests(unittest.TestCase):
    def test_list_of_names(self):
        self.assertEqual(greet_many(["Sam", "Ada"]), ["Hello, Sam!", "Hello, Ada!"])

    def test_one_pass_iterator_is_consumed_once(self):
        consumed = []

        def names():
            for name in ["Sam", "Ada"]:
                consumed.append(name)
                yield name

        self.assertEqual(greet_many(names()), ["Hello, Sam!", "Hello, Ada!"])
        self.assertEqual(consumed, ["Sam", "Ada"])

    def test_preserves_order_and_duplicates(self):
        self.assertEqual(
            greet_many(iter(["Bo", "Ada", "Bo"])),
            ["Hello, Bo!", "Hello, Ada!", "Hello, Bo!"],
        )

    def test_trims_names(self):
        self.assertEqual(greet_many(["  Sam\t", "\nAda "]), ["Hello, Sam!", "Hello, Ada!"])

    def test_skips_blank_names(self):
        self.assertEqual(greet_many(["", "   ", "Sam", "\t\n"]), ["Hello, Sam!"])

    def test_empty_input(self):
        self.assertEqual(greet_many([]), [])
        self.assertEqual(greet_many(iter(())), [])

    def test_returns_list(self):
        self.assertIsInstance(greet_many(n for n in ["Sam"]), list)

    def test_uses_greet_with_name_only(self):
        # Works with any greet that takes just a name: the current greet(name)
        # and a greet(name, *, salutation="Hello") alike.
        with mock.patch.object(greetings, "greet", side_effect=lambda name: f"Hi {name}") as fake:
            self.assertEqual(greet_many([" Sam "]), ["Hi Sam"])
        fake.assert_called_once_with("Sam")


if __name__ == "__main__":
    unittest.main()
