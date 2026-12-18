# 1. Print all elements
# inp = [10,20,30,40,50]
# i = 0
# while(i<len(inp)):
#     print(inp[i],end=" ")  
#     i+=1  

# 2. Print elements with their indexes
# inp = [5, 8, 12, 15]
# i = 0
# while(i<len(inp)):
#     print(f"{i} : {inp[i]}")
#     i+=1

# 3. Print the first and last elements 
# inp = [11, 22, 33, 44, 55]
# firstNum = 0
# lastNum = 0
# i = 0
# while(i<len(inp)):
#     if(i==0):
#         firstNum = inp[i]
#     if(i==len(inp)-1):
#         lastNum = inp[i]
#     i+=1
# print(f"First Number: {firstNum}")
# print(f"Last Number: {lastNum}")

# 4. Print elements at even indexes 
# inp =  [10, 20, 30, 40, 50, 60] 
# i = 0
# while(i<len(inp)):
#     if(i%2==0):
#         print(inp[i],end=" ")
#         i+=1
#     i+=1

# 5. Print elements at odd indexes 
# inp =  [10, 20, 30, 40, 50, 60] 
# i = 0
# while(i<len(inp)):
#     if(i%2!=0):
#         print(inp[i],end=" ")
#         i+=1
#     i+=1

# 6. Count the number of elements
# inp = [3, 6, 9, 12, 15] 
# count = 0
# for value in inp:
#     count+=1
# print(count)

# 7. Find the sum of all elements 
# inp = [10, 20, 30, 40] 
# i = 0
# sum = 0
# while(i<len(inp)):
#     sum+=inp[i]
#     i+=1
# print(sum)

# 8. Find the average of list elements 
# inp = [10, 20, 30, 40] 
# i = 0
# sum = 0
# length = len(inp)
# while(i<length):
#     sum += inp[i]

# 9. Find the sum of even elements
# inp =[1,2,3,4,5,6]
# i = 0
# sum = 0
# while(i<len(inp)):
#     if(inp[i]%2==0):
#         sum+=inp[i]
#         i+=1
#     i+=1
# print(sum)
    
# 10. Find the sum of odd elements 
# inp = [1,2,3,4,5,6]
# i,sum = 0,0
# while(i<len(inp)):
#     if(inp[i]%2!=0):
#         sum += inp[i]
#         i+=1
#     i+=1
# print(sum)

# 11. Print only even elements 
# Inp = [11, 14, 17, 20, 23, 26] 
# i = 0
# even = []
# while(i<len(Inp)):
#     if(Inp[i]%2==0):
#         even.append(Inp[i])
#         i+=1
#     i+=1
# print(even)

# 12. Print only odd elements
# Inp =  [2, 5, 8, 11, 14, 17]
# i,Odd = 0,[]
# while(i<len(Inp)):
#     if(Inp[i]%2!=0):
#         Odd.append(Inp[i])
#         i+=1
#     i+=1
# print(Odd)

# 14. Find the largest element 
# Inp = [12, 45, 7, 89, 34]
# lar_Num = 0
# i = 0
# while(i<len(Inp)):
#     if(Inp[i]>lar_Num):
#         lar_Num = Inp[i]
#         i+=1
#     i+=1
# print(lar_Num)

# 15. Find the smallest element 
# inp = [12, 45, 7, 89, 34] 
# i,Smal_num = 0,inp[0]
# while(i<len(inp)):
    

















x= [1,1,1,1,2,1,1,1,1,2,1,1,1,1,1,2,11,1,1]
loc = []
z= 0
for i in range(0,len(x)):
    y = x.index(2,z)
    loc.append(i)
    z = y+1
    if(i>len(x)):
        break
print(loc)


# x = [1,1,1,1,2,1,1,1,1,2,1,1,1,1,1,2,11,1,1]
# duplicates = []
# for i in range(len(x)):
#     if x[i] in x[:i] and x[i] not in duplicates:
#         duplicates.append(x[i])
# print(duplicates)
    
