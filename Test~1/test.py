# 1) Print Natural Numbers
# for i in range(10):
#     print(i,end=" ")

# 2) Print Even Numbers
# for i in range(1,11):
#     if(i%2==0):
#         print(i,end=" ")

# 3) Print Odd Numbers in Reverse
for i in range(15,0,-1):
    if(not(i%2==0)):
        print(i,end=" ")

# 4) Multiples of a Number
# n = 7
# for i in range(1,6):
#     print(7*i,end=" ")

# 5) Square Number Series
# for i in range(1,6):
#     print(i*i,end=" ")

# 6) Cube Number Series
# for i in range(1,6):
#     print(i*i*i,end=" ")

# 7) Cumulative Sum Series                     to be solved
# n = 1
# for i in range(1,6):
    
    


# 8) Alternate Number Series
# for i in range(1,12):
#      if(not(i%2==0)):
#          print(i,end=" ")

# 9) Increasing Difference Series                     to be solved
# sum = 1
# for i in range(1,7):
#     if(i==1):
#         print(sum,end=" ")
#         sum += 2
#         continue
#     print(sum,end=" ")
#     sum += 2

# 10) Reverse Series — Skip Multiples of 3
# for i in range(10,0,-1):
#     if(i%3==0):
#         continue
#     print(i,end=" ")


# 11) Solid Square Pattern
# for i in range(5):
#     for j in range(5):
#         print("*",end=" ")
#     print()

# 12) Right-Angled Triangle
# for i in range(5):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()

# 13) Inverted Right-Angled Triangle
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print()

# 14) Increasing Number Triangle
# for i in range(1,6):
#     n=1
#     for j in range(i):
#         print(n,end=" ")
#         n += 1 
#     print()

# 15) Hollow Square Pattern
# for i in range(1,6):
#     for j in range(1,6):
#         if((i==1 or i==5) or (j==1 or j==5)):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# 16) Pyramid Pattern                     to be solved
# space = 2
# star = 1
# for i in range(1,6):
#     for j in range(1,space+1):
#         if(j<=space):
#             print("_",end=" ")
#         else:
#             print("* ",end=" ")
#     space -=1
#     print()

# 17) Hollow Right-Angled Triangle
# for i in range(1,6):
#     for j in range(i):
#         if(j==i-1 or i==5 or j==0):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# 18)  Diamond Pattern
# for i in range(1,10):
#     if(i<=5):
#         for j in range(i):
#             print("*",end=" ")
#     else:
#         for j in range(10-i):
#             print("*",end=" ")
#     print()
        
# 19) Hollow Pyramid Pattern
# space = 4
# star = 1
# for i in range(1,6):
#     for j in range(1,6):
#         if(j<=space):
#             print(" ",end=" ")
#         else:
#             for a in range(star):
#                 if(a==0 or a==star-1 or i==5):
#                     print("*",end=" ")
#                 else:
#                     print(" ",end=" ")
#             break
#     space -= 1
#     star += 2
#     print()

# 20) Hollow Diamond Pattern
# space = 4
# star = 1
# for i in range(1,10):
#     if(i<=5):
#         for j in range(space):
#             print(" ",end=" ")
#         for a in range(star):
#             if(a==0 or a==star-1):
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#         space -= 1
#         star += 2
#     else:
#         if(space==-1):
#             space = 1
#             star = 7
#         for j in range(space):
#             print(" ",end=" ")
#         for a in range(star):
#             if(a == 0 or a==star-1):
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#         space += 1
#         star -= 2
#     print()

# 21) Fibonacci Series
# n=7
# a = 0
# b = 1
# for i in range(1,n+1):
#     print(a,end=" ")
#     res = a+b
#     a=b
#     b=res

# 22) Prime Numbers
# n = 20
# for i in range(2,n+1):
#     for j in range(2, i):
#         if i % j == 0:
#             break
#     else:
#         print(i,end=" ")
        
# 23) Armstrong Number
# n = 153
# temp = n
# sum = 0
# length = len(str(n))
# for a in range(1,n):
#     if(temp == 0):
#         break
#     digit = temp % 10
#     sum = sum + (digit**length)
#     temp //= 10
# if(sum == n):
#     print(sum,"is an Armstrong number")
# else:
#     print("Not")

# 24) Palindrome Number
# n = 121
# temp = n
# rev = 0
# for i in range(1,n):
#     if(n==0): break
#     digit = n%10
#     rev = rev*10 + digit
#     n //= 10
# if(temp==rev):
#     print("Palindrome Number")
# else:
#     print("Not")

# 25) Factorial of a Number
# n=5
# sum = 1
# for i in range(n,0,-1):
#     sum = sum*i
# print(sum)

# 26) Count the Digits
# n = 58392
# length = len(str(n))
# print(length)

# 27. Sum of Digits
# n = 5832
# total = 0
# for i in range(1,n):
#     digit = n%10
#     total += digit
#     n //= 10
# print(total)

# Q29. Sum of Odd Digits
# n = 583246
# total = 0
# for i in range(1,n):
#     digit = n%10
#     if(not(digit%2==0)):
#         total += digit
#     n //= 10
# print(total)

# Q30. Count Even and Odd Digits
# n = 583246
# even = 0
# odd = 0
# for i in range(len(str(n))):
#     digit = n % 10
#     if digit % 2 == 0:
#         even += 1
#     else:
#         odd += 1
#     n //= 10
# print("Even digit: ",even,"Odd Digit: ",odd)

# Q31. Reverse a Number
# n = 12345
# rev = 0
# for i in range(1, n + 1):
#     if n == 0:
#         break
#     digit = n % 10
#     rev = rev * 10 + digit
#     n //= 10
# print("Reversed number =", rev)

# Q32. First and Last Digit Sum
# n = 58329
# last = n % 10
# first = n
# for i in range(1, n + 1):
#     if(n==0): break
#     if first < 10:
#         break
#     first //= 10
# total = first + last
# print("Sum =", total)

# Q33. Product of Digits
# n = 2345
# p = 1
# for i in range(1, n + 1):
#     if n == 0:
#         break
#     digit = n % 10
#     p *= digit
#     n //= 10
# print("Product of digits =", p)

# Q34. Largest and Smallest Digit
# n = 583209
# largest = 0
# smallest = 9
# for i in range(1, n + 1):
#     if n == 0:
#         break
#     digit = n % 10
#     if digit > largest:
#         largest = digit
#     if digit < smallest:
#         smallest = digit
#     n //= 10
# print("Largest digit =", largest)
# print("Smallest digit =", smallest)


# Q35. Check Strong Number
# num = 145
# temp = num
# total = 0
# for i in range(1,num):
#     if(temp == 0):
#         break
#     digit = temp % 10
#     sum = 1
#     for j in range(digit,1,-1):
#         sum = sum * j
#     temp //=10
#     total += sum
# if(total == num):
#     print(num,"is a Strong Number")
# else:
#     print(num,"not a strong number")


n = int(input("Enter the Number: "))
rev = 0
for i in range(n,0,-1):
    
    if(i==0): break
    digit = n%10
    rev = rev*10+(digit)
    n //= 10
print(rev)