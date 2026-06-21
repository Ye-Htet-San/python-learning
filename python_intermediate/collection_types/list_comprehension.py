"""
List Comprehensions are useful way of quickly creating lists whose contents abey a rule.


"""
cubes=[ i**3 for i in range(5)]
print(cubes) # [0, 1, 8, 27, 64] 

nums =[ i*2 for i in range(10)]
print(nums) # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

"""
A list comprehension can also contain an if statement to enforce a condition on values in the list.

"""
evens=[i**2 for i in range(10)  if i**2 %2 == 0]
print(evens)