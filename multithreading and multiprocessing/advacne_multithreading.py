from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import time


# ==========================================
# THREAD POOL EXECUTOR EXAMPLE
# ==========================================

def print_number(number):
    time.sleep(1)
    return f"Number: {number}"


def thread_pool_demo():
    print("\n----- ThreadPoolExecutor Demo -----")

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    start_time = time.time()

    with ThreadPoolExecutor(max_workers=3) as executor:
        results = executor.map(print_number, numbers)

        for result in results:
            print(result)

    end_time = time.time()

    print(f"Thread Pool Execution Time: {end_time - start_time:.2f} seconds")


# ==========================================
# PROCESS POOL EXECUTOR EXAMPLE
# ==========================================

def square(number):
    time.sleep(2)
    return f"Square of {number} = {number * number}"


def process_pool_demo():
    print("\n----- ProcessPoolExecutor Demo -----")

    numbers = [1, 2, 3, 4, 5, 11, 12, 14]

    start_time = time.time()

    with ProcessPoolExecutor(max_workers=3) as executor:
        results = executor.map(square, numbers)

        for result in results:
            print(result)

    end_time = time.time()

    print(f"Process Pool Execution Time: {end_time - start_time:.2f} seconds")


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":
    thread_pool_demo()
    process_pool_demo()