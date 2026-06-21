"""
Raising Exceptions 
 

You can throw (or raise) exceptions when some condition occurs. 

For example, when you take user input that needs to be in a specific format, you can throw an exception when it does not meet the requirements.

This is done using the raise statement.
"""

# num =102
# if num > 100:
#     raise ValueError

# try:
#     print(1/0)
# except ZeroDivisionError:
#     raise ValueError

# name="123"
# raise NameError("Invalide name!") # This makes it easier for other developers to understand why you raised the exception.

try:
  print(1)
  print(20 / 0)
  print(2)
except ZeroDivisionError:
  print(3)
finally:
  print(4)