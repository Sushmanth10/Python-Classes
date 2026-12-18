# Fibonacci series
# sum =0
# for i in range(1,10):
#     if(i == 2):
#         sum = 1
#         continue
#     sum += sum
# print(sum)


# Palindrome number
# n = 1234321
# temp = n
# rev = 0
# for i in range(len(str(n))):
#     if(temp==0):
#         break
#     digit = temp%10
#     rev = rev * 10 + digit
#     temp //= 10
# if(n == rev):
#     print("palindrome")
# else:
#     print("Not")

# 	Armstrong number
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
#     print("Armstrong number")
# else:
#     print("Not")


# 	Factorial
# n = 28
# temp = n
# sum = 0
# for i in range(1,(n // 2)+1):
#     if(temp==0):
#         break
#     if(temp%i == 0):
#         sum = sum+i
# if(sum == n):
#     print("perfect")
# else:
#     print("No")

# Strong number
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
#         print(sum)
#     temp //=10
#     total += sum
# if(total == num):
#     print("Strong")
# else:
#     print("not")



# n = 1234522789
# largest = 0
# second = 0
# third = 0
# for i in range(1,n):
#     if(n==0):
#         break
#     digit = n%10
#     if(digit > largest):
#         third = second
#         second = largest
#         largest = digit
#     elif(digit < largest and second<digit):
#         third = second
#         second = digit
#     elif(digit < second and third <digit):
#         third = digit
#     n //= 10
# print(third)



# reverse of a number
# n = 58392
# rev = 0
# for i in range(1,n):
#     if n==0 : break
#     digit = n%10
#     rev= rev*10 + digit
#     n //= 10
# print(rev)

# count
# n = 5253555
# count = 0
# for i in range(1,n):
#     if n==0 : break
#     digit = n%10
#     if(digit == 5) : count += 1
#     n //= 10
# print(count)


# n =24862
# for i in range(1,n):
#     if n==0: break
#     digit = n%10
#     if(not(digit%2==0)):
#         print("All are not even numbers")
#         break
#     else:
#         print("All are even numbers")
#     n //= 10