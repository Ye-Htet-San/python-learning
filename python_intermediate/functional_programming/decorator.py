"""
Decorators 
Decorators provide a way to modify functions using other functions. 

This is ideal when you need to extend the functionality of functions that you don't want to modify.

"""

"""
a decorator is a function that takes another function and extends its behavior without explicitly modifying it. 
Think of it like a gift wrap: the gift (the original function) stays the same, but the wrapping adds a new look or functionality around it.

"""
def decor(func): # We define a function named decor. It expects one argument, func, which is the function we want to "wrap."
    def wrap(): # Inside decor, we define a nested function called wrap. This is the "wrapping paper" that will contain the new logic.
        print("============") # This is the first bit of extra behavior. It prints a line of equals signs.
        func() # This is the magic moment: we call the original function that was passed in as func.
        print("============") # We add more extra behavior by printing another line of equals signs.
    return wrap # The decor function finishes by returning the wrap function itself (without calling it yet!).
def print_text(): # We define a simple function that just prints "Hello world!". This is our "gift."
    print("Hello world!")

decorated =decor(print_text) # We pass print_text into decor. decor returns the wrap function, and we store that in a variable called decorated.

decorated() # We finally call the decorated variable. This executes the wrap function, which prints the lines and calls our original "Hello world!".

"""
def decor(func):
    def wrap():
        print("============")
        func()
        print("============")
    return wrap

print_text=decor(print_text)
print_text()


This pattern can be used at any time, to wrap any function.

Python provides support to wrap a function in a decorator by pre-pending the function definition with a decorator name and the " @ " symbol.

If we are defining a function we can "decorate" it with the "@" symbol like:
"""
def decor(func):
    def wrap():
        print("============")
        func()
        print("============")
    return wrap
@decor
def print_text():
    print("Hello world!")

print_text();
