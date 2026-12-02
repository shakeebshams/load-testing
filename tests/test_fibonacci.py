import unittest
import json
from fibonacci import get_fibonacci_range, get_fibonacci_by_value_range
from main import app

class TestFibonacci(unittest.TestCase):
    def test_get_fibonacci_range_basic(self):
        # F(1)=1, F(2)=1, F(3)=2, F(4)=3, F(5)=5
        self.assertEqual(get_fibonacci_range(1, 5), [1, 1, 2, 3, 5])
        self.assertEqual(get_fibonacci_range(3, 5), [2, 3, 5])

    def test_get_fibonacci_range_invalid(self):
        self.assertEqual(get_fibonacci_range(0, 5), [])
        self.assertEqual(get_fibonacci_range(5, 3), [])
        self.assertEqual(get_fibonacci_range(-1, 5), [])

    def test_get_fibonacci_range_1000(self):
        result = get_fibonacci_range(1, 1000)
        self.assertEqual(len(result), 1000)
        self.assertEqual(result[0], 1)
        self.assertEqual(result[1], 1)
        self.assertEqual(result[2], 2)
        # 1000th Fibonacci number check
        self.assertEqual(result[999], 43466557686937456435688527675040625802564660517371780402481729089536555417949051890403879840079255169295922593080322634775209689623239873322471161642996440906533187938298969649928516003704476137795166849228875)

    def test_get_fibonacci_by_value_range_basic(self):
        # Fibonacci values between 1 and 10: 1, 1, 2, 3, 5, 8
        self.assertEqual(get_fibonacci_by_value_range(1, 10), [1, 1, 2, 3, 5, 8])
        self.assertEqual(get_fibonacci_by_value_range(5, 20), [5, 8, 13])

    def test_get_fibonacci_by_value_range_invalid(self):
        self.assertEqual(get_fibonacci_by_value_range(10, 5), [])

    def test_get_fibonacci_by_value_range_1000(self):
        result = get_fibonacci_by_value_range(1, 1000)
        self.assertEqual(result, [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987])

    def test_flask_endpoint_by_value(self):
        client = app.test_client()
        response = client.get('/fibonacci?type=value&start=1&end=1000')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['type'], 'value')
        self.assertEqual(data['count'], 16)
        self.assertEqual(data['result'], [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987])

    def test_flask_endpoint_by_index(self):
        client = app.test_client()
        response = client.get('/fibonacci?type=index&start=1&end=5')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['type'], 'index')
        self.assertEqual(data['count'], 5)
        self.assertEqual(data['result'], [1, 1, 2, 3, 5])

    def test_flask_endpoint_invalid_params(self):
        client = app.test_client()
        response = client.get('/fibonacci?type=value&start=abc&end=1000')
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)

if __name__ == '__main__':
    unittest.main()
