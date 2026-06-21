"""
Exception Handling 
When an exception occurs, the program stops executing.

To handle exceptions, and to call code when an exception occurs, you can use a try/except statement.

The try block contains code that might throw an exception. If that exception occurs, the code in the try block stops being executed, and the code in the except block is run. If no error occurs, the code in the except block doesn't run.

For example:
"""
try:
    num1=7
    num2=0
    print(num1/num2)
    print("Done calculation")
except ZeroDivisionError:
    print("An error occurred")
    print("due to zero division")

"""

A try statement can have multiple different except blocks to handle different exceptions.

Multiple exceptions can also be put into a single except block using parentheses, to have the except block handle all of them.
"""
try:
    variable =10
    print(variable + "hello")
    print(variable / 2)
except ZeroDivisionError:
    print("Divided by zero")
except (ValueError,TypeError):
    print("Error occured")


"""

"""
try:
    meaning=42
    print(meaning/0)
    print("the meaning of life")
except(ValueError,TypeError):
    print("ValueError or TypeError occured")
except ZeroDivisionError:
    print("Divided by zero")