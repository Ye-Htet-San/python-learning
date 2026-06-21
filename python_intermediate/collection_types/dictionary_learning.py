"""
This is learing section of python Dictionary

Dictionaries are collection type and allow to map arbirary keys to values.

Dictionaries can be indexded in the same way as lists,using square brackets containing keys.
"""

dictionary_var={
    1:"one",
    2:"two",
    False:True,
    "List":[1,2,3,4,5],
    "name":"Mg Mg"
} # dictionary example
print(dictionary_var[False]) 
print(dictionary_var["name"]) # Output is Mg Mg


""" 
Dictionary Functions

in / not in,
get
"""
nums={
    1:"one",
    2:"two",
    3:"three",
}
print(1 in nums) # it shows true because the key 1 is actually exist in the nums dictionary.
print("three" in nums) # it shows flase because the key named three is not exist in the nums dictionary. 
print( 4 not in nums) # it shows true because 4 is not included in the key of nums.
print(5 in nums) # it shows false because 5 is not included in the key of nums.


"""
A useful dictionary function is get. 
It does the same thing as indexing, 
but if the key is not found in the dictionary 
it returns another specified value instead.

#crd w3School
"""
pairs={
    1:"apple",
    "orange":[2,3,4],
    True:False,
    12:"True",
}

print(pairs.get("orange")) # it shows its result as [2,3,4] beacuse the key "orange" is actually include in the pairs
print(pairs.get(7,42)) # it shows 42 because 7 is not included in the key so it return its default value
print(pairs.get(12345,"NotFound")) 

fib = {
    1: 1, 
    2: 1, 
    3: 2, 
    4: 3}
print(fib.get(4, 0) + fib.get(7, 5))