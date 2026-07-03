import threading
import time


# Function to print numbers
def print_numbers():
    for i in range(5):
        print(f"Number: {i}")
        time.sleep(2)  # Simulating I/O operation


# Function to print letters
def print_letters():
    for letter in "ABCDE":
        print(f"Letter: {letter}")
        time.sleep(2)  # Simulating I/O operation


if __name__ == "__main__":

    # Start timer
    start_time = time.time()

    # Create threads
    t1 = threading.Thread(target=print_numbers)
    t2 = threading.Thread(target=print_letters)

    # Start threads
    t1.start()
    t2.start()

    # Wait for threads to finish
    t1.join()
    t2.join()

    # End timer
    end_time = time.time()

    print(f"\nExecution Time: {end_time - start_time:.2f} seconds")