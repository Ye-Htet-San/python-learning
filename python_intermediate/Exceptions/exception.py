"""
Exception occurs when something goes wrong,due to incorrect code or input.When an exception occurs, the program immediately stops.

The following code produces the ZeroDivisionError exception by trying to divide 7 by 0.

"""

num1 =7
num2 =0
print(num1 / num2)

"""
line 10, in <module>
    print(num1 / num2)
          ~~~~~^~~~~~
ZeroDivisionError: division by zero

An exception is an event, which occurs during the execution of a program that disrupts the normal flow of the program.
"""
"""

Different exceptions are raised for different reasons. 

Common exceptions:

ImportError: an import fails;

IndexError: a list is indexed with an out-of-range number;

NameError: an unknown variable is used;

SyntaxError: the code can't be parsed properly; 

TypeError: a function is called on a value of an inappropriate type;

ValueError: a function is called on a value of the correct type, but with an inappropriate value.

Python has several other built-in exceptions, such as ZeroDivisionError and OSError. Third-party libraries also often define their own exceptions.
"""