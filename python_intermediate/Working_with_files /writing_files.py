"""
To write to files you use the write method.
"""
file = open("/home/ye/Downloads/text.txt","w")
file.write("This has been written to a file")
file.close()

file = open("/home/ye/Downloads/text.txt","r")
print(file.read())
file.close()
"""
In case the file already exists, its entire content will be replaced when you open it in write mode using "w".
"""

"""

If you want to add content to an existing file, you can open it using the "a" mode, which stand for "append": 
"""
file = open("/home/ye/Downloads/text.txt","a")

file.write("\nThe Da Vinci Code")
file.close()

file=open("/home/ye/Downloads/text.txt","r")
print(file.read())
file.close()

"""
The write method returns the number of bytes written to a file, if successful.
"""

msg= "Hello World!"

file = open("/home/ye/Downloads/text.txt","a")
amount_written=file.write(msg)
print(amount_written)
file.close()