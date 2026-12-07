# 1. Count the number of digits in a given number

# num = int(input("enter a no."))
# leng = len(str(num))
# print(leng)



# 2. Print the reverse of a given number

# n = int(input("Enter the number:"))
# reverse = 0

# for i in range(len(str(n))):
#     digit= n % 10
#     reverse = reverse *10+ digit
#     n = n//10
# print(reverse)



# 3. Check if a number is a palindrome **********************************************
    
# n = int(input("enter a no."))
# num = n
# reverse = 0

# for i in range(len(str(n))):
#     digit = n%10
#     reverse = reverse * 10 + digit
#     n = n//10
# print(reverse)

    
# if num == reverse:
#     print("palindrome")
# else:
#     print("no")



# 4. Find the sum of digits of a number *********************************
# n = abs(int(input("enter a digit: ")))
# sum = 0

# for i in str(n):
#     sum += int(i)
# print(sum)


# 5. Check if a number is an Armstrong number *****************************

# n = int(input("enter a no.: "))
# arm = 0
# num = n


# for i in range(len(str(n))):
#     digit = n%10
#     arm = arm + (digit**3)
#     n = n//10
# print(arm)
# if arm == num:
#     print("yes")
# else: 
#     print("no")


# 6. Check if a number is a perfect number

# n = int(input("enter a no.:"))
# sum = 0
# num = n
# for i in range(1,n):
#     if n%i ==0:
#         sum = sum + i
# if sum == num:
#     print("yes")
# else:
#     print("no")

# 7. Print all prime numbers between 1 and 100 ********************************
# count=0
# for i in range(2,101):
#     count=0

#     for j in range(1,101):
#         if i%j ==0:
#             count = count + 1

#     if count==2:
#         print(i)


# 8. Check if a number is prime or not


# n = int(input("enter a no.: "))
# count = 0

# for i in range(1,n+1):
#     if n%i==0:
#         count = count+1
#     if count==2:
#         print("prime")
#     else:
#         print("not prime")



# 9. Print Fibonacci series up to n terms

# n = int(input("Enter number of terms: "))
# a =0
# b=1
# for i in range(0,n):
#     print(a)
#     c=a+b
#     a=b
#     b=c
    
    
# 10. Print sum of first n terms of Fibonacci series. *****************************************
# n = int(input("Enter number of terms: "))
# a=0
# b=1
# sum=0
# for i in range(0,n):
#     sum = sum + a
#     c=a+b
#     a=b
#     b=c

# print(sum)
