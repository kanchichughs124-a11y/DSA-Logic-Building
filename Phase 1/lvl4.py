# 1. Check whether a character is a letter, digit or neither

# value = input("enter something")

# if value.isalpha():
#     print("letter")
# elif value.isnumeric():
#     print("digit")
# else:
#     print("neither")



# 2. FizzBuzz – divisible by 3, 5 or both
# Question: Print:
# - Fizz if divisible by 3.
# - Buzz if divisible by 5.
# - FizzBuzz if divisible by both.


# num = int(input("Enter a number: "))

# if num % 3 == 0 and num % 5 == 0:
#     print("FizzBuzz")
# elif num % 3 == 0:
#     print("Fizz")
# elif num % 5 == 0:
#     print("Buzz")
# else:
#     print("Not divisible")


# Question: Take three numbers and print the middle value (neither maximum nor minimum).

# num = int(input("enter a number"))

# a = num // 100
# b = num // 10 % 10
# c = num % 10

# numbers = [a,b,c]
# numbers.sort()

# print(numbers[1])



# Question: Take 24-hour time (hours and minutes) and print AM or PM.


# hour = int(input("Enter hour: "))
# minute = int(input("Enter minutes: "))

# if hour < 0 or hour > 23 or minute < 0 or minute > 59:
#     print("Invalid time")
# elif hour < 12:
#     print("AM")
# else:
#     print("PM")



# Question: Take income and age. Check whether eligible for tax.

# Conditions:
# - Age greater than 18.
# - Income greater than ₹5 lakh.



# age = int(input("age"))
# income = int(input("income"))

# if age > 18 and income > 500000:
#     print("yessss")
# else:
#     print("noooo")



# Question: Take two numbers and check:
# - Both numbers are positive.
# - Their sum is less than 100.

# num1 = int(input("enter num 1"))
# num2 = int(input("enter num 2"))

# if num1>0 and num2>0 and num1+num2 < 100:
#     print("yayyy")
# else: 
#     print("NOOOOOOO")


# Question: Take a digit from 0–9 and print its word form.

# num = int(input("Enter a digit: "))

# if num == 0:
#     print("Zero")
# elif num == 1:
#     print("One")
# elif num == 2:
#     print("Two")
# elif num == 3:
#     print("Three")
# elif num == 4:
#     print("Four")
# elif num == 5:
#     print("Five")
# elif num == 6:
#     print("Six")
# elif num == 7:
#     print("Seven")
# elif num == 8:
#     print("Eight")
# elif num == 9:
#     print("Nine")
# else:
#     print("Invalid digit")


# Question: Take electricity units consumed and calculate the bill using if-else. ******************************************

# The question doesn't provide electricity rates, so we'll use these example rates to practise:
# Units consumed	Rate

# First 100 units	₹1.5/unit
# Next 100 units	₹2.5/unit
# Above 200 units	₹4/unit


# units = int(input("enter units consumed")) 

# if units <= 100:
#     bill = (units*1.5)
# elif units <= 200:
#     bill = 100 * 1.5 + (units-100)*2.5
# elif units >= 200:
#     bill = 100 * 1.5 + 100*2.5 + (units-200)*4
# print("bill is:", bill)


# Question: Take a password and check:  ************************************************
# - Length must be at least 8 characters.
# - It must contain at least one digit.


# pswrd = input("enter your password")

# hasdigit = False

# for ch in pswrd:
#     if ch.isnumeric():
#         hasdigit = True

# if len(pswrd) >= 8 and hasdigit == True:
#     print("valid")
# else:
#     print("invalid")