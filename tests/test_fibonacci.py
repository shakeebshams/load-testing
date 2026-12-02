import unittest
from fibonacci import fibonacci_by_value_range, fibonacci_first_n
from main import app

class TestFibonacci(unittest.TestCase):
    def test_fibonacci_by_value_range_default(self):
        # Default range 1 to 1000
        result = fibonacci_by_value_range(1, 1000)
        expected = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987]
        self.assertEqual(result, expected)

    def test_fibonacci_by_value_range_custom(self):
        # Range 10 to 100
        result = fibonacci_by_value_range(10, 100)
        expected = [13, 21, 34, 55, 89]
        self.assertEqual(result, expected)

    def test_fibonacci_by_value_range_invalid(self):
        # Invalid ranges
        self.assertEqual(fibonacci_by_value_range(-5, 10), [])
        self.assertEqual(fibonacci_by_value_range(100, 10), [])

    def test_fibonacci_first_n(self):
        # First 0, 1, 5, 10 Fibonacci numbers
        self.assertEqual(fibonacci_first_n(0), [])
        self.assertEqual(fibonacci_first_n(1), [0])
        self.assertEqual(fibonacci_first_n(5), [0, 1, 1, 2, 3])
        self.assertEqual(len(fibonacci_first_n(1000)), 1000)

    def test_flask_endpoint_range(self):
        # Test the Flask endpoint for range
        client = app.test_client()
        response = client.get('/fibonacci?type=range&start=1&end=1000')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['type'], 'range')
        self.assertEqual(data['count'], 16)
        self.assertEqual(data['sequence'][-1], 987)

    def test_flask_endpoint_first_n(self):
        # Test the Flask endpoint for first_n
        client = app.test_client()
        response = client.get('/fibonacci?type=first_n&n=10')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['type'], 'first_n')
        self.assertEqual(data['count'], 10)
        self.assertEqual(data['sequence'], [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])

    def test_flask_endpoint_invalid_params(self):
        # Test invalid query parameters
        client = app.test_client()
        response = client.get('/fibonacci?type=range&start=abc')
        self.assertEqual(response.status_code, 400)
        
        response = client.get('/fibonacci?type=first_n&n=xyz')
        self.assertEqual(response.status_code, 400)

if __name__ == '__main__':
    unittest.main()
