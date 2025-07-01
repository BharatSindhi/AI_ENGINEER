# Multithreading in Python involves running multiple threads (smaller units of a process) concurrently within a single process. Threads share the same memory space, which makes them lightweight and suitable for I/O-bound tasks, like reading/writing files or network operations.

# Key Concepts:
# Thread: The smallest unit of a process that can be scheduled by the operating system.

# GIL (Global Interpreter Lock): A mutex that protects access to Python objects, preventing multiple native threads from executing Python bytecodes at once. This makes CPU-bound threading less effective in Python due to the GIL.

import threading

def print_numbers():
    for i in range(10):
        print(i)

def print_letters():
    for letter in 'abcdefghij':
        print(letter)

# Creating threads
thread1 = threading.Thread(target=print_numbers)
thread2 = threading.Thread(target=print_letters)

# Starting threads
thread1.start()
thread2.start()

# Waiting for threads to complete
thread1.join()
thread2.join()
