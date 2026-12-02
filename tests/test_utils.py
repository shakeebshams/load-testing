import unittest
import math
from utils import format_duration

class TestFormatDuration(unittest.TestCase):
    def test_standard_seconds(self):
        self.assertEqual(format_duration(1500), "1.5 s")
        self.assertEqual(format_duration(1000), "1 s")
        self.assertEqual(format_duration(2000), "2 s")
        self.assertEqual(format_duration(10000), "10 s")

    def test_standard_milliseconds(self):
        self.assertEqual(format_duration(250), "250 ms")
        self.assertEqual(format_duration(0), "0 ms")
        self.assertEqual(format_duration(999), "999 ms")

    def test_float_values(self):
        self.assertEqual(format_duration(1500.0), "1.5 s")
        self.assertEqual(format_duration(250.0), "250 ms")
        self.assertEqual(format_duration(0.5), "0.5 ms")
        self.assertEqual(format_duration(1234.56), "1.235 s")
        self.assertEqual(format_duration(999.9), "999.9 ms")
        self.assertEqual(format_duration(0.001), "0.001 ms")

    def test_negative_values(self):
        self.assertEqual(format_duration(-1500), "-1.5 s")
        self.assertEqual(format_duration(-250), "-250 ms")
        self.assertEqual(format_duration(-1000), "-1 s")

    def test_invalid_types(self):
        with self.assertRaises(TypeError):
            format_duration(None)
        with self.assertRaises(TypeError):
            format_duration("1500")
        with self.assertRaises(TypeError):
            format_duration([1500])

    def test_nan_and_inf(self):
        with self.assertRaises(ValueError):
            format_duration(float('nan'))
        with self.assertRaises(ValueError):
            format_duration(float('inf'))
        with self.assertRaises(ValueError):
            format_duration(float('-inf'))

if __name__ == "__main__":
    unittest.main()
