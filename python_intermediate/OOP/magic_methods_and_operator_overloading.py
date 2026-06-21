"""
-Magic methods are special methods which have double underscores at the beginning and end of their names.
-They are also known as dunders.
-So far, the only one we have encountered is __init__,but there are several others.
-They are used to create functionality that can't be represented as a normal method.
-One common use of them is operator overloading.
-This means defining operators for custom classes that allow operators such as + and * to be used on them.
-An example magic methods is __add__ for +.
"""

class Vector2D:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,other):
        return Vector2D(self.x + other.x,self.y+other.y)
first=Vector2D(5,7)
second=Vector2D(3,9)
result=first+second

print(result.x)
print(result.y)

"""
Above code is a classic example of Operator Overloading in Python. It allows you to define how the standard plus sign (+) behaves when used with your custom objects.Here is the step-by-step breakdown of how your Vector2D class works.1. The Blueprint (class Vector2D)A vector in 2D space is essentially a pair of numbers: $x$ (horizontal) and $y$ (vertical). By creating this class, you are telling Python, "I want to treat these two numbers as a single unit."2. The Constructor (__init__)Pythondef __init__(self, x, y):
    self.x = x
    self.y = y
When you write first = Vector2D(5, 7), Python calls this method. It takes the values 5 and 7 and "sticks" them to the specific object (self) so that the object remembers its coordinates.3. The "Magic" Method (__add__)This is where the magic happens. Normally, Python doesn't know how to add two custom objects together.Pythondef __add__(self, other):
    return Vector2D(self.x + other.x, self.y + other.y)
When you write result = first + second, Python internally translates it to:result = first.__add__(second)self refers to first (the object on the left of the +).other refers to second (the object on the right of the +).The method creates and returns a brand new Vector2D object where the $x$ values are added together and the $y$ values are added together.Step-by-Step Execution Flowfirst = Vector2D(5, 7): Create a vector at $(5, 7)$.second = Vector2D(3, 9): Create a vector at $(3, 9)$.result = first + second:Python sees the + and looks for the __add__ method in first.It calculates $5 + 3 = 8$ for $x$.It calculates $7 + 9 = 16$ for $y$.It returns a new Vector2D(8, 16).print(result.x): Outputs 8.print(result.y): Outputs 16.Real-World Project UsageIn professional software development, you rarely use vectors just to add numbers; you use them to represent physical properties or data points.1. Game Development (Character Movement)In a 2D game (like Stardew Valley or Among Us), your character's position is a vector. If your character is at (x, y) and you press the "Right" key, you add a "Velocity" vector to their "Position" vector to move them.Pythonplayer_pos = Vector2D(100, 100)
velocity = Vector2D(5, 0) # Moving 5 units to the right

# Every frame, update position
player_pos = player_pos + velocity 
2. GPS and Mapping ToolsIf you are building an app like Google Maps, you represent locations or displacements between points as vectors. If you want to find a point that is 5 miles North and 2 miles East of a current coordinate, you add a displacement vector to the current location vector.3. Data Science (Feature Vectors)In Machine Learning, a "Vector" might represent a user's preferences.Vector A: User 1's love for (Action movies, Romance movies) $\rightarrow (10, 2)$.Vector B: User 2's love for (Action movies, Romance movies) $\rightarrow (8, 5)$.Adding them together could represent the "combined preference" of a household when the algorithm tries to recommend a movie both people would like.
"""


"""

More magic methods for common operators:

__sub__ for -

__mul__ for *

__truediv__ for /

__floordiv__ for //

__mod__ for %

__pow__ for **

__and__ for &

__xor__ for ^

__or__ for |

The expression x + y is translated into x.__add__(y). 

However, if x hasn't implemented __add__, and x and y are of different types, then y.__radd__(x) is called. 

There are equivalent r methods for all magic methods just mentioned.

Example:

"""
class SpecialString:
    def __init__(self,cont):
        self.cont=cont
    
    def __truediv__(self,other):
        line="="* len(other.cont)
        return "\n".join([self.cont,line,other.cont])
spam=SpecialString("spam")
hello=SpecialString("Hello World!")

print(spam/hello)

"""
Python also provides magic methods for comparisons.

__lt__ for <

__le__ for <=

__eq__ for ==

__ne__ for !=

__gt__ for >

__ge__ for >=

 If __ne__ is not implemented, it returns the opposite of __eq__. 

There are no other relationships between the other operators.
"""

class SpecialString2:
    def __init__(self,cont):
        self.cont=cont
    
    def __gt__(self,other):
        for index in range(len(other.cont)+1):
            result= other.cont[:index]+ ">" + self.cont
            result += ">" + other.cont[index:]
            print(result)

spam2=SpecialString2("spam")
eggs=SpecialString2("eggs")
spam2> eggs

"""
There are several magic methods for making classes act like containers.

__len__ for len()

__getitem__ for indexing

__setitem__ for assigning to indexed values

__delitem__ for deleting indexed values

__iter__ for iteration over objects (e.g., in for loops)

__contains__ for in

There are many other magic methods that we won't cover here, such as __call__ for calling objects as functions, and __int__, __str__, and the like, for converting objects to built-in types.
"""
# example

import random

class VagueList:
    def __init__ (self,cont):
        self.cont=cont
    def __getitem__(self,index):
        return self.cont[index+ random.randint(-1,1)]

    def __len__(self):
        return random.randint(0,len(self.cont)*2)
vauge_list=VagueList(["A","B","C","D","E"])
print(len(vauge_list))
print(len(vauge_list))
print(vauge_list[2])
print(vauge_list[2])