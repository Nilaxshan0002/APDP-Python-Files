import unittest
from cal import add, sub, mul, div


class TestCal(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(5, 3), 8)

    def test_sub(self):
        self.assertEqual(sub(5, 3), 2)

    def test_mul(self):
        self.assertEqual(mul(5, 3), 15)

    def test_div(self):
        self.assertEqual(div(6, 3), 2)


if __name__ == "__main__":
    unittest.main()