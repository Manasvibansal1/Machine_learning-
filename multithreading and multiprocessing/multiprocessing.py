# multiprocessing_demo.py

import multiprocessing
import time


def square_numbers():
    """Function to calculate square numbers."""
    for i in range(5):
        time.sleep(1)
        print(f"Square: {i * i}")


def cube_numbers():
    """Function to calculate cube numbers."""
    for i in range(5):
        time.sleep(1.5)
        print(f"Cube: {i * i * i}")


if __name__ == "__main__":

    start_time = time.time()

    # Create processes
    p1 = multiprocessing.Process(target=square_numbers)
    p2 = multiprocessing.Process(target=cube_numbers)

    # Start processes
    p1.start()
    p2.start()

    # Wait for processes to finish
    p1.join()
    p2.join()

    end_time = time.time()

    print(f"\nTotal Execution Time: {end_time - start_time:.2f} seconds")