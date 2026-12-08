# # sum of numbers
# n = int(input("enter the number"))
# total = 0 
# for i in range(1,n):
#     if(n==0):
#         break
#     digit = n%10
#     total += digit
#     n //= 10
# print(total)

# n = 58392                  1  Done
# total = 0
# for i in range(1,n):
#     digit = n%10
#     total += digit
#     n //= 10
# print(total)

# n = int(input("Enter the number: "))         2 done
# print(len(str(n)))

# n = 583927                                      3  done
# evenLen = 0
# for i in range(1,len(str(n))):
#     digit = n%10
#     if(digit % 2==0):
#         evenLen += 1
#     n //=10
# print(evenLen)


# n = 583927                                    4 done
# oddLen = 0
# for i in range(1,len(str(n))+1):
#     digit = n%10
#     if(digit % 2!=0):
#         oddLen += 1
#     n //=10
# print(oddLen)
    
# n = 583927                    5 done
# sumEven = 0
# for i in range(1,len(str(n))+1):
#     digit = n%10
#     if(digit%2==0):
#         sumEven += digit
#     n //= 10
# print(sumEven)



# n = 583927                   6 done
# oddEven = 0
# for i in range(len(str(n))+1):
#     digit = n%10
#     if(digit%2 !=0):
#         oddEven += digit
#     n //= 10
# print(oddEven)


# n = 583927                    7  done
# LarNum = 0
# for i in range(len(str(n))+1):
#     digit = n%10
#     if(digit > LarNum):
#         LarNum = digit
#     n //= 10
# print(LarNum)

# n = 583927                    8 DOne
# SmallNum = 9
# for i in range(len(str(n))):
#     digit = n%10
#     if(digit < SmallNum):
#         SmallNum = digit
#     n //= 10
# print(SmallNum)

# n = 583927
# reverse = ""
# for i in str(n):
#     reverse = i + reverse
# print(reverse)


#count how many times 5 occurs in the given number 
# count=0
# num8=12345555533
# while num8!=0:
#     digit=num8%10
#     num8=num8//10
#     if(digit==5):
#         count=count+1
# print("the count of 5 digit numbers is ",count)

#find the product of all digits in the given number 
# product=1
# num9=1235
# for i in range(1,num9):
#     digit=num9%10
#     num9=num9//10
#     if(num9==0):
#         continue
#     product=product*digit
    
# print("The product of all digits in the given number is",product)

#Count the occurrences of a given digit in the number.
# num10=12345555567
# count=0
# o=int(input("enter the digit you want to check"))
# while num10!=0:
#     digit=num10%10
#     num10=num10//10
#     if(digit==o):
#         count=count+1
# print(o,"occurs",count,"times")

#Find the difference between the sum of even digits and the sum of odd digits.
# num11=24333
# difference=0
# evensum=0
# oddsum=0
# while num11!=0:
#     digit=num11%10
#     num11=num11//10
#     if(digit%2==0):
#         evensum=evensum+digit
#     elif(digit%2!=0):
#         oddsum=oddsum+digit
# difference=evensum-oddsum
# print("the difference between the sum of even digits and the sum of odd digits is ",difference)

#Find the first digit and last digit of the given number
# num12=123456748
# lastdigit=num12%10
# while num12>=10:
#     num12=num12//10
# firstdigit=num12
# print("the last digit in the given number is ",lastdigit)
# print("the first digit in the given number is ",firstdigit)

# Check whether all digits in the given number are even.
# num14 = 2434
# odd = 0
# while num14 > 0:
#     digit = num14 % 10
#     if digit%2!= 0:
#         odd=1
#     num14=num14//10
# if odd==0:
#     print("All digits are even")
# else:
#     print("Not all digits are even")

# Check whether all digits in the given number are odd.
# num15 = 3333
# even = 0
# while num15 > 0:
#     digit = num15 % 10
#     if digit%2== 0:
#         even=1
#     num15=num15//10
# if even==0:
#     print("All digits are Odd")
# else:
#     print("Not all digits are odd")

#Find the second largest digit in the given number.
# num16=3456469
# largest=0
# secondlargest=0
# while num16!=0:
#     digit=num16%10
#     num16=num16//10
#     if(digit>largest):
#         secondlargest=largest
#         largest=digit
#     elif(digit>secondlargest and digit!=largest):
#         secondlargest=digit
# print("the second largest digit of the given number is ",secondlargest)


#check whether the given number is palindrome or not 
# num=int(input("enter any number you want to check"))
# original=num
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num=num//10
# if original == rev:
#     print("this is a palindrome number ")
# else:
#     print("this is not a palindrome number")

#find the given number is armstrong or not
# num=int(input("enter any number"))
# original=num
# digits=len(str(num))
# total=0
# while num > 0:
#     digit=num%10
#     total=total + digit**digits
#     num=num//10
# if total == original:
#     print("this number is a armstrong number")
# else:
#     print("this number is not a armstrong number")

# Check whether the given number is a Strong number or not
# num = 123
# temporary = num
# total = 0
# while num>0:
#     digit=num % 10
#     fact=1
#     for i in range(1, digit + 1):
#         fact = fact * i
#     total=total+fact
#     num=num//10
# if total==temporary:
#     print("Strong number")
# else:
#     print("Not a Strong number")



# Perfect Number

# num = int(input("Enter a number: "))
# original = num
# total = 0
# for digit in str(num):
#     digit = int(digit)
#     factorial = 1
#     for i in range(1, digit + 1):
#         factorial = factorial * i
#     total = total + factorial
# if total == original:
#     print(original, "is a Strong Number")
# else:
#     print(original, "is not a Strong Number")


# for j in range(1,6):
#     for i in range(1,6):
#         # if(((j==1 or j==5) and (i==1 or i==5)) or (j==3 and i == 3)):
#         if(not(j==1 or j==5 or i==1 or i==5 or (j==3 and i==3))):
#             print("*", end= " ")
#         else:
#             print(" ",end=" ")
#     print()
for j in range(1,6):
    for i in range(1,6):
        # if((j==1 and i==1) or(j==2 and i==2) or (j==3 and i==3) or (j==4 and i==4) or(j==5 and i==5) or (i==1)):
        if(j>=i):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()