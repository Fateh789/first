

# name = input ("Enter your name: ")
# height = float(input("Enter your height: "))  # Convert to float

# # Input validation
# while True:
#     try:  
#         age = int(input("Enter your age: "))  # Convert to integer
#         break                              # Exit loop if input is valid
#     except ValueError:
#         print("Invalid input. Please enter a valid number!")


# # Output validation
# print(f"Hello, {name}!")
# print(f"You are {age} years old and {height} feet tall")
    
# # EXERCISES:

# Simple calculator 

# num1 = float(input("Enter first number: "))
# operation = input("Enter operation (+, -, *, /): ")
# num2 = float(input("Enter second number: "))

# if operation == "+":
#     result = num1 + num2
#     print(f"{num1} + {num2} = {result}")
# elif operation == "-":
#     result = num1 - num2
#     print(f"{num1} - {num2} = {result}")
# elif operation == "*":
#     result = num1 * num2
#     print(f"{num1} * {num2} = {result}")
# elif operation == "/":
#     if num2 != 0:
#         result = num1 / num2
#         print(f"{num1} / {num2} = {result}")
#     else:
#         print("Error: Cannot divide by zero!")
# else:
#     print("Invalid operation! Please use +, -, *, or /")

# MAKESURE tekan ctrl S supaya FILE IS SAVE AND UPDATED


# num1 = float(input("Enter first number: "))
# operation = input("Enter operation (+, -, *, /): ")
# num2 = float(input("Enter second number: "))

# if operation == "+":
#     result = num1 + num2
#     print(f"{num1} + {num2} = {result}")
# elif operation == "-":
#     result = num1 - num2
#     print(f"{num1} - {num2} = {result}")
# elif operation == "*":
#     result = num1 * num2
#     print(f"{num1} * {num2} = {result}")
# elif operation == "/":
#     if num2 != 0:
#         result = num1 / num2
#         print(f"{num1} / {num2} = {result}")
#     else:
#         print("Error: Cannot divide by zero!")
# else:
#     print("Invalid operation! Please use +, -, *, or /")

# # EXERCISES:
# # Create a simple quiz program with 3 questions. At the end of the quiz, display score.

# Simple Quiz Program

score = 0

# Question 1
print("Question 1: how many colors use in traffic light ?")
answer1 = input("Your answer: ").lower()
if answer1 == "3":
    print("✓ Correct!\n")
    score += 1
else:
    print("✗ Wrong! The answer is 3.\n")

# Question 
print("Question 2: What is the value of PI?")
answer2 = input("Your answer: ")
if answer2 == "3.142":
    print("✓ Correct!\n")
    score += 1
else:
    print("✗ Wrong! The answer is 3.142.\n")

# Question 3
print("Question 3: What is the largest animal on earth?")
answer3 = input("Your answer: ").lower()
if answer3 == "elephant":
    print("✓ Correct!\n")
    score += 1
else:
    print("✗ Wrong! The answer is elephant.\n")

# Display final score
print("+" * 40)
print(f"Quiz Complete! Your score: {score}/3")
print("+" * 40)


#GUNA CTRL + S UNTUK SAVE FILE AND UPDATE CHANGES
#GUNA CTRL /+ UNTUK COMMENT DAN UNCOMMENT CODE
