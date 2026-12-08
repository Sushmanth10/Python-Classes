# printing every numbers seperately
# n = int(input("enter the number"))
# for i in range(1,n):
#     if(n==0):
#         break
#     digit = n%10
#     print(digit)
#     n //= 10

# sum of all numbers
# n = int(input("Enter the number: "))
# sum = 0
# for i in range(1,n):
#     if(n==0): break
#     digit = n%10
#     sum += digit
#     n //= 10
# print(sum)

# sum of even numbers
# n = int(input("Enter the number: "))
# even_sum = 0
# odd_sum = 0
# for i in range(1,n):
#     if(n==0): break
#     digit = n%10
#     if(digit%2==0):
#         even_sum += digit
#     else:
#         odd_sum += digit
#     n //= 10
# print("Even: ",even_sum,",Odd: ",odd_sum)

# Second Highest number
n = int(input("Enter the number: "))
temp = n
highNum = 0
sec_High = 0
for i in range(1,n):
    if(n==0): break
    digit = n%10
    if(digit > highNum):
        sec_High = highNum
        highNum = digit
    n //= 10
print(sec_High,temp)