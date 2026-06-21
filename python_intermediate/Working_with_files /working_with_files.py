"""
It is good practice to avoid wasting resources by making sure that files are always closed after they have been used. One way of doing this is to use try and finally.
"""
try:
    file = open("/home/ye/Downloads/text.txt")
    cont=file.read()
    print(cont)
finally:
    file.close() # This ensures that the file is always closed, even if an error occurs.

"""

An alternative way of doing this is by using with statements.This creates a temporary variable (often called f),  which is only accessible in the indented block of the with statement. 
"""

with open("/home/ye/Downloads/text.txt") as file:
    print(file.read()) # The file is automatically closed at the end of the with statement, even if exceptions occur within it.
