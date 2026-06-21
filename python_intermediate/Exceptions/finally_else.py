"""
finally 

After a try/except statement, a finally block can follow. It will execute after the try/except block, no matter if an exception occurred or not.
"""
# try:
#     print("Hello")
#     print(1/0)
# except ZeroDivisionError:
#     print("Divided by Zero")
# finally:
#     print("This code will run no matter what")

"""
The finally block is useful, for example, when working with files and resources: 
it can be used to make sure files or resources are closed or released regardless of whether an exception occurs.
"""

"""
Else
The else statement can also be used with try/except statements.
In this case, the code within it is only executed if no error occurs in the try statement.

"""

# try:
#     print(1)
# except ZeroDivisionError:
#     print(2)
# else:
#     print(3)

# try:
#     print(1/0)
# except ZeroDivisionError:
#     print(4)
# else:
#     print(5)

# try:
#   print(1)
#   print(1 + "1" == 2)
#   print(2)
# except TypeError:
#   print(3)
# else:
#   print(4)


x = 0
try:
  x+=1
  raise ValueError
except NameError:
  x+=1
except ValueError:
  x+=1
else:
  x+=1
finally:
  x+=1

print(x)