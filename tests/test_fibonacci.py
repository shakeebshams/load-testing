import unittest
from fibonacci import get_fibonacci_sequence, count_fibonacci

class TestFibonacci(unittest.TestCase):
    def test_fibonacci_small_range(self):
        # Fibonacci numbers up to 10: 1, 1, 2, 3, 5, 8
        expected = [1, 1, 2, 3, 5, 8]
        self.assertEqual(get_fibonacci_sequence(1, 10), expected)
        self.assertEqual(count_fibonacci(1, 10), len(expected))

    def test_fibonacci_zero_start(self):
        # Fibonacci numbers from 0 to 10: 0, 1, 1, 2, 3, 5, 8
        expected = [0, 1, 1, 2, 3, 5, 8]
        self.assertEqual(get_fibonacci_sequence(0, 10), expected)
        self.assertEqual(count_fibonacci(0, 10), len(expected))

    def test_fibonacci_one_million(self):
        # Let's verify the count up to 1,000,000
        # F(30) = 832040
        # F(31) = 1346269
        # So the Fibonacci numbers up to 1,000,000 should end with 832040.
        seq = get_fibonacci_sequence(1, 1000000)
        self.assertEqual(seq[-1], 832040)
        # F(0)=0, F(1)=1, F(2)=1, ..., F(30)=832040.
        # Excluding F(0)=0, there are 30 terms (from F(1) to F(30)).
        self.assertEqual(len(seq), 30)
        self.assertEqual(count_fibonacci(1, 1000000), 30)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            get_fibonacci_sequence(-1, 10)
        with self.assertRaises(ValueError):
            get_fibonacci_sequence(10, 5)

if __name__ == "__main__":
    unittest.main()
