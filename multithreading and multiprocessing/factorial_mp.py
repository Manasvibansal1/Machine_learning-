# factorial_multiprocessing.py

import multiprocessing
import math
import sys
import time

# Increase maximum digits allowed for large integer string conversions
sys.set_int_max_str_digits(100000)

# Function to calculate factorial
def calculate_factorial(number):
    print(f"Calculating factorial of {number}")
    result = math.factorial(number)
    return result

if __name__ == "__main__":

    # Large numbers
    numbers = [5000, 6000, 7000, 8000]

    start_time = time.time()

    # Create a pool of worker processes
    with multiprocessing.Pool() as pool:
        results = pool.map(calculate_factorial, numbers)

    end_time = time.time()

    # Display information about results
    for num, factorial_result in zip(numbers, results):
        print(
            f"Factorial of {num} calculated successfully "
            f"(digits: {len(str(factorial_result))})"
        )

    print(f"\nTime taken: {end_time - start_time:.4f} seconds")