

# # Example on if-else: 2 conditions
# print ("=" * 25)
# age = int(input ("What is your age ? : "))

# if age >= 18:
#    print("Woah!!! You are an adult.")
# else:
#    print("Hhhmmm...You are a minor.")

# print ("=" * 25)
   

# # Example on if-elif-else: more than 2 conditions
# score = int(input ("Enter your score: "))

# if score >= 90:
#    grade = "A"
# elif score >= 80:
#    grade = "B"
# elif score >= 70:
#    grade = "C"
# elif score >= 60:
#    grade = "D"
# else:
#    grade = "F"

# print(f"Your grade is : {grade}")
# print ("=" * 25)

# # Example using AND: BOTH conditions must be TRUE
# print ("=" * 30)
# user_age = int(input ("What is your age ? : "))
# has_license = True

# if user_age >= 18 and has_license:
#    print("Good! You are allowed to drive")
# else:
#    print("Sorry , you are not allowed to drive")

# print ("=" * 30)

# # Example using OR: AT LEAST ONE condition must be TRUE
# day = str(input ("What day is today ? : "))
# if day == "Saturday" or day == "Sunday":
#    print("It's the weekend!")
# else:
#    print("It's a weekday.")

# print ("=" * 30)

# # # Example using NESTED CONDITIONS: CONDITION WITHIN CONDITION

# weather = "sunny"
# temperature = 75
# if weather == "sunny":
#    if temperature > 70:
#       print("It's sunny and warm.")
#    else:
#       print("It's sunny but cool")

# # EXERCISE:

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))  
bmi = weight / (height ** 2)
print ("=" * 25)

print(f"Your BMI is: {bmi:.3f}")  #to give BMI answer with 3 decimal places
#print(f"Your BMI is: {weight / (height ** 2)}") 
# # if use dis,gonna have many decimal places
if bmi < 18.5:
    print("You are underweight.")
elif 18.5 <= bmi < 25:
    print("You are normal weight.")
elif 25 <= bmi < 30:
    print("You are overweight.")
else:
    print("You are obese.")
print ("=" * 25)

#GUNA CTRL + S UNTUK SAVE FILE AND UPDATE CHANGES
#GUNA CTRL /+ UNTUK COMMENT DAN UNCOMMENT CODE

