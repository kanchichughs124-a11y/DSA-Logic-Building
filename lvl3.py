# Q1. Take a 3-digit number and check if all digits are distinct.               ***************************************************

# num = int(input("enter a 3 digit number"))
# a = num//100;
# b= num//100%10;
# c = num%10;

# if a!=b and b!=c:
#     print("distinct")
# else:
#     print("not distinct")


# Q2. Take a 3-digit number and determine if the middle digit is largest, smallest, or neither. 

# num = int(input("enter a 3 digit number"))
# a = num//100;
# b= num//100%10;
# c= num%10;

# if b>a and b>c:
#     print("b is largest")

# elif b<a and b<c:
#     print("b is smallest")
# else:
#     print("neither")



# Q3. Take a 4-digit number and check if the first and last digits are equal.

# num = int(input("enter a 4 digit number"))
# a = num//1000;
# d = num%10;

# if a == b :
#     print("equal")
# else:
#     prit("no")

# Q4. Check whether a given integer is single-digit, double-digit, or multi-digit.


# num = int(input("Enter a number: "))

# if num >= 0 and num <= 9:
#     print("single digit")

# elif num >= 10 and num <= 99:
#     print("double digit")

# elif num >= 100 and num <= 999:
#     print("triple digit")

# else:
#     print("multi digits")


# Q5. Check if a number is a multiple of 7 or ends with 7.

# num = int(input("Enter a number"))
# if num % 7 ==0:
#     print("multiple of 7")
# elif num%10 == 7:
#     print("Last digit is 7")
# else:
#     print("neither")


# Q6. Take coordinates (x, y) and determine which quadrant the point lies in.


# x = int(input("Enter x: "))
# y = int(input("Enter y: "))

# if x > 0 and y > 0:
#     print("I")

# elif x < 0 and y > 0:
#     print("II")

# elif x < 0 and y < 0:
#     print("III")

# elif x > 0 and y < 0:
#     print("IV")

# else:
#     print("Point lies on an axis or origin")


# Q7. Check if an amount can be evenly divided into 2000, 500, and 100 currency notes.

# amount = int(input("Enter amount: "))

# if amount % 2000 == 0:
#     print("Can be divided into 2000 notes")
# else:
#     print("Cannot be divided into 2000 notes")

# if amount % 500 == 0:
#     print("Can be divided into 500 notes")
# else:
#     print("Cannot be divided into 500 notes")

# if amount % 100 == 0:
#     print("Can be divided into 100 notes")
# else:
#     print("Cannot be divided into 100 notes")




# Q8. Check if a number lies within the range [100, 999].

# num = int(input("Enter a number: "))

# if num >= 100 and num <= 999:
#     print("Number is within range")
# else:
#     print("Number is outside range")



# Q9. Take two angles of a triangle and compute the third angle.
# angle1 = int(input("enter angle1"))
# angle2 = int(input("enter angle 2"))
# sum = angle1 + angle2
# angle3 = 180-sum 

# print(angle3)



# Q10. Check whether a number is a perfect square (without using the square root function). ************************************************DOUBT
num = int(input("Enter a number: "))

i = 0

while i * i <= num:
    if i * i == num:
        print("Perfect square")
        break
    i = i + 1
else:
    print("Not a perfect square")