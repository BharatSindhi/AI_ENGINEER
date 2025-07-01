# List comprehensions provide a concise way to create lists. They consist of brackets containing an expression followed by a for clause, and then zero or more for or if clauses. The expressions can be anything, meaning you can put in all kinds of objects in lists.

#  syntax : [expression for item in iterable if condition]

li=[1,2,3,4,5,46,]
even=[i for i in li if i%2==0]
print(even)




squares = [x**2 for x in range(10)]
print(squares)
# Output: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
