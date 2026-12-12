

























































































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
