import unittest

from greetings import greet


class GreetingTests(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Sam"), "Hello, Sam!")

    def test_trims_name_and_salutation(self):
        self.assertEqual(greet(" Sam Lee\t", salutation=" Good morning "), "Good morning, Sam Lee!")

    def test_blank_salutation(self):
        self.assertEqual(greet("Sam", salutation=" \t"), "Hello, Sam!")

    def test_blank_name(self):
        self.assertEqual(greet(" \n", salutation="Hi"), "Hi, there!")

    def test_empty_inputs(self):
        self.assertEqual(greet("", salutation=""), "Hello, there!")

    def test_salutation_is_keyword_only(self):
        with self.assertRaises(TypeError):
            greet("Sam", "Hi")
