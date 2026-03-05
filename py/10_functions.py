

# Functions with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")

# Function with return values
def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(result) 

# Default parameters
def greet_with_title(name, title="Mr."):
    return f"Hello, {title} {name}!"

print(greet_with_title("Smith"))  # "Hello, Mr. Smith!"
print(greet_with_title("Johnson", "Dr."))  # "Hello, Dr. Johnson!"

# Exercises:
# 1. Write a function that checks if a number is prime.

# Method 1: Using a loop
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


# Method 2: 
def is_prime(number):
    if number < 2:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False
    return True

# Test the function
print(is_prime(11))  # True
print(is_prime(15))  # False
print(is_prime(2))   # True
print(is_prime(1))   # False




