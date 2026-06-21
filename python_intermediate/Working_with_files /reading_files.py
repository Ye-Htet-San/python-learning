"""
The contents of a file that has been opened in text mode can be read using the read method. 

We have created a books.txt file on the server which includes titles of books. Let's read the file and output the content:
"""

# file = open("/home/ye/Downloads/text.txt")
# cont= file.read()
# print(cont) # This will print all of the contents of the file.

"""
To read only a certain amount of a file, you can provide the number of bytes to read as an argument to the read function. 

Each ASCII character is 1 byte: 
"""
# print(file.read(5)) # This will read the first 5 characters of the file
# print(file.read(9)) # , then the next 9.
# print(file.read()) #Calling the read() method without an argument will return the rest of the file content.

# file.close()

"""
To retrieve each line in a file, you can use the readlines() method to return a list in which each element is a line in the file.
"""
# file = open("/home/ye/Downloads/text.txt")

# for line in file.readlines():
#     print(line)

# file.close()

""" If you do not need the list for each line, you can simply iterate over the file variable"""

file = open("/home/ye/Downloads/text.txt")

for line in file:
    print(line)
file.close()
