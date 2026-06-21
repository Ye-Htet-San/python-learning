"""
Sets

Sets are similar to lists or dictionaries. 

They are created using curly braces, and are unordered, which means that they can't be indexed. 

Due to the way they're stored, it's faster to check whether an item is part of a set using the in operator, rather than part of a list.

"""

num_set={1,2,3,4,5,}
print(3 in num_set)

# sets cannot contain duplicate elements

letters = {"a", "b", "c", "d"}
if "e" not in letters:
  print(1)
else: 
  print(2)

"""
You can use the add() function to add new items to the set, 
and remove() to delete a specific element:
"""
nums={
  1,2,3,4,5,6,
}
print(nums) # {1, 2, 3, 4, 5, 6}

nums.add(-7)
print(nums) # {1, 2, 3, 4, 5, 6, -7}

nums.remove(3)
print(nums) # {1, 2, 4, 5, 6, -7}

vowels={"a","b","c","c","d","d","d","e" }
print(vowels) # {'e', 'd', 'a', 'c', 'b'} u will see the ouput is not ordered because set is unorder and duplicate elements will automatically get removed from the set.
print(len(vowels))

"""

Sets can be combined using mathematical operations.

The union operator | combines two sets to form a new one containing items in either. 

The intersection operator & gets items only in both. 

The difference operator - gets items in the first set but not in the second. 

The symmetric difference operator ^ gets items in either set, but not both. 

"""
first={1,2,3,4,5,6}
second={4,5,6,7,8,9}

print(first | second) # union operator  {1, 2, 3, 4, 5, 6, 7, 8, 9}
print(first & second) # intersection operator  {4, 5, 6}
print(first - second) # difference operator {1,2,3}
print(second - first) # difference operator {7,8,9}
print(first ^ second) # symmetric difference {1,2,3,7,8,9}