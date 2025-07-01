""" In Python, the @property decorator is a built-in decorator that allows you to define methods in a class that can be accessed like attributes. This is particularly useful for implementing getters, setters, and deleters in an object-oriented way. The primary advantage of using the @property decorator is that it allows for controlled access to instance attributes, enabling encapsulation and abstraction.

Here's how the @property decorator works:

Getter: To define a getter method, you use the @property decorator above a method. This method will be called when you access the attribute.

Setter: To define a setter method, you use the @<property_name>.setter decorator. This method will be called when you try to assign a value to the attribute.

Deleter: To define a deleter method, you use the @<property_name>.deleter decorator. This method will be called when you try to delete the attribute."""








class Person:
    def __init__(self, name):
        self._name = name  # Private attribute

    @property
    def name(self):
        """Getter for the name attribute."""
        return self._name

    @name.setter
    def name(self, value):
        """Setter for the name attribute."""
        if not isinstance(value, str):
            raise ValueError("Name must be a string.")
        self._name = value

    @name.deleter
    def name(self):
        """Deleter for the name attribute."""
        print("Deleting name...")
        del self._name

# Usage
p = Person("Alice")
print(p.name)  # Access the name using the getter

p.name = "Bob"  # Modify the name using the setter
print(p.name)

del p.name  # Delete the name using the deleter



"""Explanation
Getter Method:

The method name is defined with the @property decorator. This allows p.name to call the name method and return the value of _name.
Setter Method:

The method name is decorated with @name.setter. This allows p.name = "Bob" to call the setter method and update the value of _name.
Deleter Method:

The method name is decorated with @name.deleter. This allows del p.name to call the deleter method and delete the _name attribute."""