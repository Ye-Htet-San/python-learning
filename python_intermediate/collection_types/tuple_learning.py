"""
Tuples are very similar to lists, except that they are immutable(they cannot be changed).
They are created using parentheses  () rather than square brackets [],{}

# crd SoloLearn
"""
# example

words=("spam","eggs","sausages")
print(words[0]) # can access the values in the tuple with their index, 



"""
assigning a value in a tuple cause an error because they are immutable

for example

 words[1]="cheese" 

 will show an error as below

 words[1]="cheese" 
    ~~~~~^^^
TypeError: 'tuple' object does not support item assignment
"""

# Tuples can be created without the parentheses 

my_tuple="one","two","three"
print(my_tuple[0])


# tuple can be nested
tuple = (1, (1, 2, 3))
print(tuple[1])

"""
Tuple unpacking 

-allows to assign each item in a collection to a variable.
"""

numbers=(1,2,3)
a,b,c=numbers
print(a)
print(b)
print(c)

A,B,*C,D=[1,2,3,4,5,6,7,8,9] # * takes all the values from the collection that are left over from the other variables.
print(A)
print(B)
print(C)
print(D)

