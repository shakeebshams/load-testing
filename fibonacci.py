def get_fibonacci_range(start: int, end: int) -> list:
    """
    Returns Fibonacci numbers from index `start` to `end` (inclusive).
    Indices are 1-based, where F(1) = 1, F(2) = 1, F(3) = 2, etc.
    """
    if start < 1 or end < 1 or start > end:
        return []
    
    sequence = []
    a, b = 1, 1
    for i in range(1, end + 1):
        if i >= start:
            sequence.append(a)
        a, b = b, a + b
    return sequence


def get_fibonacci_by_value_range(min_val: int, max_val: int) -> list:
    """
    Returns Fibonacci numbers whose values are between `min_val` and `max_val` (inclusive).
    """
    if min_val > max_val:
        return []
    
    sequence = []
    a, b = 1, 1
    while a <= max_val:
        if a >= min_val:
            sequence.append(a)
        a, b = b, a + b
    return sequence


if __name__ == "__main__":
    print("--- Fibonacci numbers with values from 1 to 1000 ---")
    by_value = get_fibonacci_by_value_range(1, 1000)
    print(f"Count: {len(by_value)}")
    print(by_value)
    print()

    print("--- First 1000 Fibonacci numbers (indices 1 to 1000) ---")
    by_index = get_fibonacci_range(1, 1000)
    print(f"Count: {len(by_index)}")
    print(f"First 5: {by_index[:5]}")
    print(f"Last 5: {by_index[-5:]}")
    print(f"1000th Fibonacci number: {by_index[-1]}")
