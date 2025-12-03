import unittest
from calc import add, subtract, multiply, divide, power, sqrt


class TestCalc(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(5, 2), 3)

    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_divide(self):
        self.assertAlmostEqual(divide(7, 2), 3.5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(1, 0)

    def test_power(self):
        self.assertEqual(power(2, 3), 8)

    def test_sqrt(self):
        self.assertAlmostEqual(sqrt(9), 3.0)

    def test_sqrt_negative(self):
        with self.assertRaises(ValueError):
            sqrt(-4)


if __name__ == '__main__':
    unittest.main()
