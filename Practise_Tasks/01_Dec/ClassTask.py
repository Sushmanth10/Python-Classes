# 1 Forward
# for i in range(1,51):
#     print(i,end=" ")
# Backward
# for i in range(50,0,-1):
#     print(i,end=" ")

# 2
# Total = 0
# for i in range(1,51):
#     Total += i
# print(Total)

# Total = 0
# for i in range(50,0,-1):
#     Total += i
# print(Total)

# 3
# for i in range(1,50):
#     if(i%2!=0):
#         print(i,end=" ")

# 4
total = 0
odd_sum = 0
even_sum = 0
for i in range(0,51):
    total += i
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i
print("Sum:", total)
print("odd numbers:", odd_sum)
print("even numbers:", even_sum)      

# 5
# total = 1
# for i in range(1,51):
#     total *= i
# print(total)

# # 6
# sum = 1
# for i in range(0,51):
#     if(i>0):
#         sum *= i
# print(sum)
# sum = 1
# for i in range(50,-1,-1):
#     if(i>0):
#         sum *= i
# print(sum)