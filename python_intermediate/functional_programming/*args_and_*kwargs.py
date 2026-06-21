"""
*args 
 
Python allows you to have functions with varying numbers of arguments.

Using *args as a function parameter enables you to pass an arbitrary number of arguments to that function. 
The arguments are then accessible as the tuple args in the body of the function.

"""
def function(name_arg,*args): # The parameter *args must come after the named parameters to a function.

#The name args is just a convention; you can choose to use another
    print(name_arg)
    print(args)
function(1,2,3,4,5,6)


"""
**kwargs 
**kwargs (standing for keyword arguments) allows you to handle named arguments that you have not defined in advance.

The keyword arguments return a dictionary in which the keys are the argument names, 
and the values are the argument values.

"""

def my_func(x,y=7, *args, **kwargs):
    print(args)
    print(kwargs)

# Quiz

my_func(2,3,4,5,6,a=7,b=8)

nums = {1, 2, 3, 4, 5, 6}
nums = {0, 1, 2, 3} & nums
nums = filter(lambda x: x > 1, nums)
print(len(list(nums)))

def power(x, y):
  if y == 0:
    return 1
  else:
    return x * power(x, y-1)
		
print(power(2, 3))

def func(**kwargs):
  print(kwargs["zero"])

func(a = 0, zero = 8)