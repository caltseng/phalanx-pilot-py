import math
import unittest

from pilot import clamp, mean, median


class ClampTests(unittest.TestCase):
    def test_within_range(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_limits(self):
        self.assertEqual(clamp(-1, 0, 10), 0)
        self.assertEqual(clamp(11, 0, 10), 10)

    def test_rejects_inverted_range(self):
        with self.assertRaises(ValueError):
            clamp(1, 10, 0)

    def test_rejects_nan_in_any_argument(self):
        for args in ((math.nan, 0, 100), (50, math.nan, 100), (150, 0, math.nan)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                clamp(*args)


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([9, 1, 2]), 4)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class MedianTests(unittest.TestCase):
    def test_median(self):
        self.assertEqual(median([9, 1, 2]), 2)
        self.assertEqual(median([4, 1, 3, 2]), 2.5)

    def test_empty(self):
        with self.assertRaises(ValueError):
            median([])


if __name__ == "__main__":
    unittest.main()
