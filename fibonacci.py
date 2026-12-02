import sys

def fibonacci_by_value_range(start: int = 1, end: int = 1000) -> list:
    """
    Returns a list of Fibonacci numbers whose values are between start and end (inclusive).
    
    Example:
        fibonacci_by_value_range(1, 1000)
        Returns: [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987]
    """
    if start < 0 or end < 0 or start > end:
        return []
    
    sequence = []
    a, b = 0, 1
    while a <= end:
        if a >= start:
            sequence.append(a)
        a, b = b, a + b
    return sequence

def fibonacci_first_n(n: int) -> list:
    """
    Returns a list of the first n Fibonacci numbers.
    
    Example:
        fibonacci_first_n(5)
        Returns: [0, 1, 1, 2, 3]
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]
    
    sequence = [0, 1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence

if __name__ == "__main__":
    print("--- Fibonacci Numbers with values from 1 to 1000 ---")
    vals = fibonacci_by_value_range(1, 1000)
    print(f"Count: {len(vals)}")
    print(f"Sequence: {vals}")
    print()
    print("--- First 1000 Fibonacci Numbers (Preview of first 10 and last 5) ---")
    first_1000 = fibonacci_first_n(1000)
    print(f"Count: {len(first_1000)}")
    print(f"First 10: {first_1000[:10]}")
    print(f"Last 5: {first_1000[-5:]}")
