import unittest

from greetings import greet


class GreetingTests(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Sam"), "Hello, Sam!")

    def test_custom_salutation(self):
        self.assertEqual(greet("Sam", salutation="Hi"), "Hi, Sam!")

    def test_strips_surrounding_whitespace(self):
        self.assertEqual(greet("  Sam \n", salutation="\tGood morning  "), "Good morning, Sam!")

    def test_keeps_inner_whitespace(self):
        self.assertEqual(greet("Sam Lee", salutation="Good day"), "Good day, Sam Lee!")

    def test_blank_salutation_falls_back_to_hello(self):
        self.assertEqual(greet("Sam", salutation=""), "Hello, Sam!")
        self.assertEqual(greet("Sam", salutation="   "), "Hello, Sam!")

    def test_blank_name_falls_back_to_there(self):
        self.assertEqual(greet(""), "Hello, there!")
        self.assertEqual(greet(" \t"), "Hello, there!")
        self.assertEqual(greet("", salutation="Hi"), "Hi, there!")

    def test_both_blank(self):
        self.assertEqual(greet(" ", salutation=" "), "Hello, there!")

    def test_salutation_is_keyword_only(self):
        with self.assertRaises(TypeError):
            greet("Sam", "Hi")


if __name__ == "__main__":
    unittest.main()
