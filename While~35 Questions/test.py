# Q1. Print Natural Numbers
# n = int(input("Enter the Number: "))
# i = 1
# while(i<=n):
#     print(i,end=' ')
#     i += 1

# Q2. Print Even Numbers
# n = 5
# i = 1
# while(i<=n*2):
#     if(i%2==0):
#         print(i,end=" ")
#         i += 1
#     else:
#         i+=1

# Q3. Print Odd Numbers in Reverse
# n,i = 15,1
# rev = []
# while(i<=n):
#     if(i%2!=0):
#         rev.append(i)
#     i += 1
# rev.reverse()
# print(rev)

# Q4. Multiples of a Number
# Number = 7
# n = 5
# i = 1
# while(i<=n):
#     print(Number*i,end=" ")
#     i += 1    

# Q5. Square Number Series
# n = 5 
# i = 1
# while(i<=n):
#     print(i*i,end=" ")
#     i+=1

# Q6. Cube Number Series
# n = 5 
# i = 1
# while(i<=n):
#     print(i*i*i,end=" ")
#     i += 1

# Q7. Cumulative Sum Series
# n = 5
# i = 1
# sum = 0
# while(i<=n):
#     sum += i
#     print(sum,end=" ")
#     i+=1

# Q8. Alternate Number Series
# n,i = 6,1
# while(i<=n*2):
#     if(i%2!=0):
#         print(i,end=" ")
#         i+=1
#     else:
#         i+=1

# Q9. Increasing Difference Series
# n = 6
# i = 1
# sum = 0
# p= 2
# while(i<=n):
#     if(i==1):
#         sum = 1
#         print(sum, end=" ")
#         i += 1
#         continue
#     sum += p
#     print(sum,end=" ")
#     p += 2
#     i+=1

# Q10. Reverse Series — Skip Multiples of 3
# n = 10
# i = 10
# while(i>=0 and i<=n):
#     if(i%3==0):
#         i-=1
#         continue
#     print(i,end=" ")
#     i-=1

# Q11. Solid Square Pattern
# n = 5
# i=1
# while(i<=5):
#     for j in range(1,6):
#         print("*",end=" ")
#     print()
#     i+=1

# Q12. Right-Angled Triangle
# n = 5
# i = 1
# while(i<=5):
#     for j in range(i):
#         print("*",end=" ")
#     print()
#     i+= 1

# Q13. Inverted Right-Angled Triangle
# n = 5
# i = 5
# while(i>=0 and i<=n):
#     for j in range(i):
#         print("*",end=" ")
#     i-=1
#     print()

# Q14. Increasing Number Triangle
# n = 5
# i = 1
# while(i<=n):
#     a = 1
#     for j in range(i):
#         print(a,end=" ")
#         a+=1    
#     i+=1
#     print()

# Q15. Hollow Square Pattern
# n = 5
# i = 1
# while(i<=5):
#     for j in range(1,6):
#         if((j==1 or j==5) or (i==1 or i==5)):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     i+=1
#     print()

# Q16. Pyramid Pattern
# n = 4
# i = 0
# while(i<=n):
#     for j in range(0,n-i):
#         print(" ",end=" ")
#     for j in range(0,i+1):
#         print(" * ",end=" ")
#     i+=1
#     print()

# Q17. Hollow Right-Angled Triangle
# n = 5
# i = 1
# while(i<=5):
#     for j in range(i):
#         if(i==5 or j==0 or j==i-1):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
#     i+= 1

# Q18. Diamond Pattern
# * 
# * * 
# * * * 
# * * * * 
# * * * * * 
# * * * * 
# * * * 
# * * 
# *
# n = 9
# i = 1
# while(i<=n):
#     if(i<=5):
#         for j in range(i):
#             print("*",end=" ")
#     else:
#         for j in range(n-i+1):
#             print("*",end=" ")
#     print()
#     i += 1

#     * 
#    * * 
#   * * * 
#  * * * * 
# * * * * * 
#  * * * * 
#   * * * 
#    * * 
#     * 
rows = 5
# for i in range(1, rows + 1):
#     # print(i)
#     print(" " * (rows - i) + "* " * i)
# for i in range(rows - 1, 0, -1):
#     print(" " * (rows - i) + "* " * i)


# Q19. Hollow Pyramid Pattern
#         * 
#       *   * 
#     *       * 
#   *           * 
# * * * * * * * * *
# space = 4
# star = 1
# n = 5
# i =1
# while(i<=n):
#     for j in range(1,6):
#         if(space>=j):
#             print(" ",end=" ")
#         else:
#             for j in range(star):
#                 if(j==0 or i==5 or j==star-1):
#                     print("*",end=" ")
#                 else:
#                     print(" ",end=" ")
#             break
#     star += 2
#     space -= 1
#     print()
#     i+=1


# Q20. Hollow Diamond Pattern
#         * 
#       *   * 
#     *       * 
#   *           * 
# *               * 
#   *           * 
#     *       * 
#       *   * 
#         * 
# space = 4
# star =1
# n = 9
# i=1
# while(i<=n):
#     if(i<=5):
#         for j in range(1,6):
#             if(space >=j):
#                 print(" ",end=" ")
#             else:
#                 for k in range(star):
#                     if(k==0 or k==star-1):
#                         print("*",end=" ")
#                     else:
#                         print(" ",end=" ")
#                 break
#         space -=1
#         star+= 2
#     if(star == 11):
#         star = 7
#         space = 1
#     if(i>5):
#         for j in range(1,6):
#             if(space>=j):
#                 print(" ",end=" ")
#             else:
#                 for k in range(star):
#                     if(k==0 or k==star-1):
#                         print("*",end=" ")
#                     else:
#                         print(" ",end=" ")
#                 break
#         space+=1
#         star -=2
#     i+=1
#     print()

# Q21. Fibonacci Series
# n = 17
# i = 1
# a=0
# b=1
# while(i<=n):
#     print(a,end=" ")
#     c = a+b
#     a=b
#     b= c
#     i+=1

# Q22. Prime Numbers
# n = 20
# i = 2
# while(i<=n+1):
#     for j in range(2,i):
#         if(i%j==0):
#             break
#     else:
#         print(i,end=" ")
#     i+=1

# Q23. Armstrong Number
# n = 153
# temp = n
# sum = 0
# length = len(str(n))
# while(n>0):
#     digit = n%10
#     sum += digit**length
#     n //= 10
# if(temp==sum):
#     print("Amstrong")
# else:
#     print("Not")

# Q24. Palindrome Number
# n = 1222221
# temp = n
# sum = 0
# while(n>0):
#     digit = n%10
#     sum = sum*10 + digit
#     n //= 10
# if(temp==sum):
#     print("Palindrome")
# else:
#     print("Not")

# Q25. Factorial of a Number
# n = 6
# sum = 1
# while(n>0):
#     for j in range(n,0,-1):
#         digit = n
#         sum = sum*digit
#         n -= 1
# print(sum)

# Q26. Count the Digits
# n = 58392
# count = 0
# while(n>0):
#     digit = n%10
#     count += 1
#     n//=10
# print(count)

# Q27. Sum of Digits
# n = 5832
# sum = 0
# while(n>0):
#     digit = n%10
#     sum += digit
#     n//=10
# print(sum)
    
# Q28. Sum of Even Digits
# n = 583246
# sum = 0
# while(n>0):
#     digit = n%10
#     if(digit%2==0):
#         sum+=digit
#     n//=10
# print(sum)

# Q29. Sum of Odd Digits
# n = 583246
# sum = 0
# while(n>0):
#     digit = n%10
#     if(digit%2 != 0):
#         sum+=digit
#     n//=10
# print(sum)

# Q30.i) Sum of  Even and Odd Digits
# n = 583246
# Even_Sum = 0
# Odd_Sum = 0
# while(n>0):
#     digit = n%10
#     if(digit%2==0):
#         Even_Sum += digit
#     else:
#         Odd_Sum += digit
#     n//=10
# print("Even sum: ",Even_Sum)
# print("Odd sum: ",Odd_Sum)

# Q30.ii) Count Even and Odd Digits
# n = 583246
# Even_Count = 0
# Odd_Count = 0
# while(n>0):
#     digit = n%10
#     if(digit%2==0):
#         Even_Count += 1
#     else:
#         Odd_Count += 1
#     n//=10
# print("Even Count: ",Even_Count)
# print("Odd Count: ",Odd_Count)

# Q31. Reverse a Number
# n = 12345
# rev = 0
# while(n>0):
#     digit = n%10
#     rev = rev*10 + digit
#     n//=10
# print(rev)


# Q32. First and Last Digit Sum
# n = 58329
# lastNum = n % 10
# first = n
# while(first >= 10):
#     first //= 10
# print(first + lastNum)

# Q33. Product of Digits
# n = 2345
# tot = 1
# while(n>0):
#     digit = n%10
#     tot = tot * digit
#     n//=10
# print(tot)

# Q34.i) Largest and seclar Digit
# n = 583209
# lar_Digit = 0
# secLar_Digit = n
# while(n>0):
#     digit = n%10
#     if(lar_Digit < digit):
#         secLar_Digit = lar_Digit
#         lar_Digit = digit
#     if(lar_Digit > digit and digit > secLar_Digit):
#         secLar_Digit = digit
#     n//=10
# print("Largest Digit: ",lar_Digit)
# print("Smallest Digit: ",secLar_Digit)

# Q34.ii) Largest and seclar Digit
# n = 583209
# lar_Digit = 0
# smallest_Digit = n
# while(n>0):
#     digit = n%10
#     if(lar_Digit < digit):
#         lar_Digit = digit
#     if(digit < smallest_Digit):
#         smallest_Digit = digit
#     n//=10
# print("Largest Digit: ",lar_Digit)
# print("Smallest Digit: ",smallest_Digit)

# Q35. Check Strong Number
# n = 145
# ran = n
# sum = 0
# while(n>0):
#     digit = n%10
#     temp = 1
#     for j in range(1,digit+1):
#         temp = temp*j
#         # print(temp)
#     n//=10
#     sum += temp
# if(ran == sum):
#     print("Strong Number")
# else:
#     print("Not")