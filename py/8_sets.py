

fruits = {"apple", "banana", "orange"}
numbers = {1, 2, 3, 4, 5}

# Set operations
fruits.add("grape")       # Add an element
fruits.remove("banana")   # Remove an element
fruits.discard("kiwi")    # Remove if exists (no error)

print(fruits)      # Output: {'apple', 'orange', 'grape'}