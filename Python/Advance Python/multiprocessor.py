# Multiprocessing involves running multiple processes concurrently, each with its own Python interpreter and memory space. This approach is suitable for CPU-bound tasks, like mathematical computations, because it can bypass the GIL.

# Key Concepts:

# Process: An instance of a program that is running independently.

# Inter-Process Communication (IPC): Methods for exchanging data between processes.




from multiprocessing import Process

def f(name):
    print('hello', name)

if __name__ == '__main__':
    p = Process(target=f, args=('bob',))
    p.start()
    p.join()
