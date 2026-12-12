

























































































# 9. Accessing an Item That Does Not Exist
# What happens if you use an index that is too big?
fruits = ("Apple", "Banana", "Orange")
print(fruits[5])

# 10. Tuple Slicing
# Slicing means selecting a part of a tuple. 
# The syntax is:
# tuple_name[start:end]
# The position is included, but the end position is not included. 
# Example:
numbers = (10, 20, 30, 40, 50)
print(numbers[1:4])

# Other examples:
numbers = (10, 20, 30, 40, 50)
print(numbers[:3])
print(numbers[2:])
print(numbers[:])

# 11. Slicing with Steps 
# A step tells Python how many positions to skip. 
numbers = (1, 2, 3, 4, 5, 6, 7, 8)
print(numbers[::2])

# Another example:
print(numbers[::3])

# 12. Reverse a Tuple 
# We can use slicing to reverse a tuple. 
animals = ("Cat", "Dog", "Rabbit", "Lion")
print(animals[::-1])

# Part 3: Tuple Functions and Methods
# 13. Finding the Number of Items with Len()
# The len() function counts the items. 
animals = ("Cat", "Dog", "Lion", "Elephant")
print(len(animals))

# 14. Checking if an Item Exists with in
# The keyword checks whether an item exists. 
fruits = ("Apple", "Banana", "Orange")
print("Apple" in fruits)
print("Mango" in fruits)

# 15. Checking if an Item Does Not Exist with not in
fruits = ("Apple", "Banana", "Orange")
print("Mango" not in fruits)

# 16. Counting Items with count()
# The count() method tells us how many times an item appears. 
numbers = (10, 20, 10, 30, 10, 40)
print(numbers.count(10))

# 17. Finding an Item's Position with index()
# The index() method finds the position of an item. 
animals = ("Cat", "Dog", "Lion", "Rabbit")
print(animals.index("Lion"))
# Important: If an item appears more than once, index() returns its first position. 
numbers = (5, 10, 5, 20)
print(numbers.index(5))

# 18. Finding the Smallest  and Largest Numbers
# Use min() and max(). 
numbers = (15, 5, 30, 10, 20)
print(min(numbers))
print(max(numbers))
