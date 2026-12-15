import unittest

from greetings import greet


class GreetingTests(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Sam"), "Hello, Sam!")
