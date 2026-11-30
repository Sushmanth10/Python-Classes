# for i in range(1,10):
#     if(not(i%2!=0 or not(i%2==0) and (i+3)>5)):
#         print(i,end=" ")
        
# #  1
# # not(T OR NOT(F) AND F)
# # NOT(T 
 
 

x = int(input("Enter the Number: "))
sum = 0
a = 1
for i in range (1,len(str(x))+1):
    sum = sum + ((x // a)%10)
    a *= 10
print(sum)