
import unittest
from addition1 import add

class TestAddition(unittest.TestCase):

    def test_positive_numbers(self):
        self.assertEqual(add(10, 20), 30)

    def test_negative_numbers(self):
        self.assertEqual(add(-5, -3), -8)

    def test_zero(self):
        self.assertEqual(add(5, 0), 5)

    def test_two_zeros(self):
        self.assertEqual(add(0, 0), 0)

if __name__ == "__main__":
    unittest.main()
