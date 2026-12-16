import unittest

from greetings import greet


class GreetingTests(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Sam"), "Hello, Sam!")

    def test_custom_salutation(self):
        self.assertEqual(greet("Sam", salutation="Hi"), "Hi, Sam!")

    def test_strips_surrounding_whitespace(self):
        self.assertEqual(greet("  Sam \n", salutation="\tHowdy  "), "Howdy, Sam!")

    def test_inner_whitespace_kept(self):
        self.assertEqual(greet("Sam Lee", salutation="Good day"), "Good day, Sam Lee!")

    def test_blank_salutation_falls_back_to_hello(self):
        for blank in ("", "   ", "\t\n"):
            with self.subTest(salutation=blank):
                self.assertEqual(greet("Sam", salutation=blank), "Hello, Sam!")

    def test_blank_name_falls_back_to_there(self):
        for blank in ("", "   ", "\n"):
            with self.subTest(name=blank):
                self.assertEqual(greet(blank), "Hello, there!")

    def test_both_blank(self):
        self.assertEqual(greet(" ", salutation=" "), "Hello, there!")

    def test_custom_salutation_with_blank_name(self):
        self.assertEqual(greet("", salutation="Hey"), "Hey, there!")

    def test_salutation_is_keyword_only(self):
        with self.assertRaises(TypeError):
            greet("Sam", "Hi")


if __name__ == "__main__":
    unittest.main()
