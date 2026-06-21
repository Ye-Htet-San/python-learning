"""
Class Methods 
Methods of objects we've looked at so far are called by an instance of a class, which is then passed to the self parameter of the method.

Class methods are different -- they are called by a class, which is passed to the cls parameter of the method. 

A common use of these are factory methods, which instantiate an instance of a class, using different parameters than those usually passed to the class constructor. 

Class methods are marked with a classmethod decorator.

Example:
"""
class Rectangle:
    def __init__(self,width,height):
        self.width=width
        self.height=height
    
    def calculate_area(self): # method
        return self.width * self.height
    
    @classmethod
    def new_square(cls,side_length): # new_square is a class method and is called on the class, rather than on an instance of the class. It returns a new object of the class cls.
        return cls(side_length, side_length)
square=Rectangle.new_square(5) # object 
print(square.calculate_area())

"""Technically, the parameters "self" and "cls" are just "conventions"; 
they could be changed to anything else. However, they are universally followed, so it is wise to stick to using them."""


"""
Static Methods

static methods are similar to class methods, except they don't receive any additional arguments;they are identical to normal functions that belong to a class.

They are marked with the staticmethod decorator.

Example:
"""
# class Pizza:
#     def __init__(self,toppings):
#         self.toppings=toppings
    
#     @staticmethod
#     def validate_topping(topping):
#         if topping =="pineapple":
#             raise ValueError("No pineapples!")
#         else:
#             return True
        
# ingredients=["cheese","onions","spam"]

# if all(Pizza.validate_topping(i) for i in ingredients):

#     pizza=Pizza(ingredients)


# To understand the difference, let’s add a class-level variable and a class method

class Pizza:
    radius=12 # A class-level variable (applies to all pizzas)

    def __init__(self,ingredients):
        self.ingredients=ingredients
    
    @staticmethod
    def validate_topping(topping):
        # just check a string; doesn't care about the Pizza class
        return topping !="pineapple"
    
    @classmethod
    def set_standard_size(cls,new_size):
        # This method can change the 'radius' for the WHOLE class
        cls.radius=new_size
    
    @classmethod
    def margherita(cls):
        # A "Factory" method: creates a specific type of pizza easily
        return cls(["mozzarella","tomatoes"])
    
# 1. Using the Factory Method
my_pizza= Pizza.margherita()
print(my_pizza.ingredients) # Output: ["mozzarella","tomatoes"]

# 2. Using the Class Method to change state
print(Pizza.radius) # Output: 12
Pizza.set_standard_size(16)
print(Pizza.radius) # Output: 16 (All future pizza are now 16)

"""
Why use one over the other?
Use @staticmethod when the logic is purely logical and "independent." If you're building a physics engine and need a function to convert degrees to radians, that's a static method. It doesn't need to know about your specific physics objects to work.

Use @classmethod when you want to provide alternative ways to create an object. This is very common in professional libraries. For example, a Date class might have a class method called from_string("2026-05-01") that parses the text and returns a Date object.
"""