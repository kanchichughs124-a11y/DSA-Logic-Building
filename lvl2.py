# Question 1. Take three sides and check if they form a valid triangle.

# num1 = int(input("Enter side 1: "))
# num2 = int(input("Enter side 2: "))
# num3 = int(input("Enter side 3: "))

# if num1+num2 > num3 and num1+num3 > num2 and num2+num3 > num1:
#     print("YES")
    
# else:
#     print("NO")

# Question 2. If the sides form a valid triangle, determine whether it is equilateral, isosceles, or scalene.


# num1 = int(input("Enter side 1: "))
# num2 = int(input("Enter side 2: "))
# num3 = int(input("Enter side 3: "))

# if num1 == num2 and num2 == num3:
#     print("Equilateral")
# elif num1 == num2 or num2 == num3 or num1 == num3:
#     print("Isosceles")
# else:
#     print("Scalene")


# Question 3. Take marks (0–100) and print the corresponding grade (A/B/C/D/F).


# marks = int(input("Enter your marks: "))

# if marks >= 90:
#     print("Grade A")
# elif marks >= 80:
#     print("Grade B")
# elif marks >= 70:
#     print("Grade C")
# elif marks >= 60:
#     print("Grade D")
# elif marks >= 0:
#     print("Grade F")
# else:
#     print("Invalid Marks")


# Question 4. Check if one of two given numbers is a multiple of the other.

# num1 = int(input("enter first no."))
# num2 = int(input("enter second no."))


# if num1 ==0 and num2==0:
#     print("NOOO")
# elif num1!=0 and num2%num1 ==0:
#     print("YES")
# elif num2!=0 and num1%num2 ==0:
#     print("YES")
# else: print("NO")

# Question 5. Take the hour of the day (0–23) and print "Good Morning", "Good Afternoon", "Good Evening", or "Good Night".


# hour = int(input("Enter the hour: "))

# if hour < 0 or hour > 23:
#     print("Invalid Hour")
# elif hour >= 5 and hour <= 11:
#     print("Good Morning")
# elif hour >= 12 and hour <= 16:
#     print("Good Afternoon")
# elif hour >= 17 and hour <= 20:
#     print("Good Evening")
# else:
#     print("Good Night")


# Question 6. Check voting eligibility for a given age (18+).


# age = int(input("enter your age"))
# if age>= 18: print("eligible")
# else: print("not eligible")

# Question 8. Take an alphabet character and check if it lies between 'a' and 'm' or 'n' and 'z'.
# letter = input("enter an alphabet").lower()

# if len(letter)>1 or not letter.isalpha() :
#     print("invalid")
# elif letter >= "a"and letter<="m":
#     print("lies beween a and m")
# elif letter >="n" and letter<="z":
#     print("lies between n and z")


# Question 9. Take a day number (1–7) and print the corresponding day name.


# day = int(input("Enter day number: "))

# if day == 1:
#     print("Monday")
# elif day == 2:
#     print("Tuesday")
# elif day == 3:
#     print("Wednesday")
# elif day == 4:
#     print("Thursday")
# elif day == 5:
#     print("Friday")
# elif day == 6:
#     print("Saturday")
# elif day == 7:
#     print("Sunday")
# else:
#     print("Invalid Day")

# Question 10. Take a month number (1–12) and print the number of days in that month (ignore leap years).


# month = int(input("enter a month"))
# if month == 1 or month == 3 or month == 5 or month == 7 or month == 8 or month == 10 or month == 12:
#     print("31 Days")
# elif month == 2:
#     print("28 days")
# elif month == 4 or month == 6 or month == 9 or month == 11 :
#     print("30 days")
# else:
#     print("invalid")