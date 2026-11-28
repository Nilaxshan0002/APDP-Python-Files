import unittest
from number import is_even

class TestNumber(unittest.TestCase):
    def test_is_even(self):
        self.assertTrue(is_even(10))

    def test_is_odd(self):
        self.assertFalse(is_even(7))

if __name__ == "__main__":
    unittest.main()