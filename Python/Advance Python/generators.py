# A generator in Python is a special type of iterator that is defined using a function rather than a class. It simplifies the process of creating iterators. When a generator function is called, it does not execute the function body immediately but returns a generator object that can be iterated over. The yield statement is used in a generator function in place of a return statement. Each yield temporarily suspends the function, saving its state, and later continues from there when the next value is requested.



def my_generator():
    yield 1
    yield 2
    yield 3
    yield 4

gen = my_generator()

for item in gen:
    print(item)




