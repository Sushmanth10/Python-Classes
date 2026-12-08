# # * * * * * 
# # * * * * * 
# # * * * * * 
# # * * * * * 
# # * * * * * 
# for i in range(1,6):
#     for j in range(1,6):
#         print("*",end=" ")
#     print()

# # *         
# # * *       
# # * * *     
# # * * * *   
# # * * * * * 
# for i in range(1,6):
#     for j in range(1,6):
#         if(i>=j):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# # * * * * * 
# #   * * * * 
# #     * * * 
# #       * * 
# #         * 
# for i in range(1,6):
#     for j in range(1,6):
#         if(i<=j):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# # *****
# # ****
# # ***
# # **
# # *
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print()

# # 1
# # 22
# # 333
# # 4444
# # 55555
# n = 1
# for i in range(1,6):
#     for j in range(i):
#         print(n,end=" ")
#     n +=1
#     print()

# # 1
# # 12
# # 123
# # 1234
# # 12345
# for i in range(1,6):
#     n = 1
#     for j in range(i):
#         print(n,end=" ")
#         n +=1
#     print()

# # 12345
# # 1234
# # 123
# # 12
# # 1
# for i in range(5,0,-1):
#     n = 1
#     for j in range(i):
#         print(n,end="")
#         n += 1
#     print()

# # *
# # **
# # ***
# # ****
# # *****
# for i in range(1,6):
#     for j in range(1,6):
#         if(j<=i):
#             print("*",end="")
#         else:
#             print(" ",end="")
#     print()

# # *
# # ***
# # *****
# # *******
# # *********
# for i in range(1,10,2):
#     for j in range(i):
#         print("*",end="")
#     print()

# # *********
# # *******
# # *****
# # ***
# # *
# for i in range(9,0,-2):
#     for j in range(i):
#         print("*",end="")
#     print()

# # *
# # ***
# # *****
# # *******
# # *****
# # ***
# # *
# # count = 1
# for i in range(1,14,2):
#     if(i<=7):
#         for j in range(i):
#             print("*",end="")
#             # count += 2
#     else:
#         for j in range(14 - i):
#             # if(j<=count):
#             print("*",end="")
#                 # count -= 2
#             # else:
#             #     print(" ",end="")
#     print()

# # *****
# # * *
# # * *
# # * *
# # *****
# for i in range(1,6):
#     for j in range(1,6):
#         if(i==1 or i==5):
#             print("*",end="")
#         else:
#             if(j==1 or j==3):
#                 print("*",end="")
#             else:
#                 print(" ",end="")
#     print()

# # *
# # **
# # * *
# # * *
# # *****
# for i in range(1,6):
#     for j in range(i):
#         if((i==3 or i==4) and j==1 or (i==4 and j==3)):
#             print(" ",end="")
#         else:
#             print("*",end="")
#     print()

# # 1
# # 2 3
# # 4 5 6
# # 7 8 9 10
# # 11 12 13 14 15
# n = 1
# for i in range(1,6):
#     for j in range(i):
#         print(n,end=" ")
#         n += 1
#     print()

# # 1
# # 01
# # 101
# # 0101
# # 10101
# for i in range(1,6):
#     for j in range(i):
#         if(j%2!=0):
#             print("0",end="")
#         else:
#             print("1",end="")
#     print()

# # * *
# # ** **
# # *** ***
# # ********
# # *** ***
# # ** **
# # * *

# for i in range(3,16,2):
#     if(i<=7):
#         for j in range(i):
#             if(j==(i//2)):
#                 print(" ",end="")
#             else:
#                 print("*",end="")
#     elif(i==9):
#         for j in range(i):
#             print("*",end="")
#     else:
#         for j in range(18 - i):
#             if(j==((18-i)//2)):
#                 print(" ",end="")
#             else:
#                 print("*",end="")
#     print()



# for i in range(10,15):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()



# for i in range(1,6):
#     for j in range(1,6):
#         if()