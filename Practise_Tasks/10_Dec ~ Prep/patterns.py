# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 
# for i in range(5):
#     for j in range(5):
#         print("*",end=" ")
#     print()

# * 
# * * 
# * * * 
# * * * * 
# * * * * * 
# for i in range(5):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()

# * * * * * 
# * * * * 
# * * * 
# * * 
# * 
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print()

# * * * * * 
#   * * * * 
#     * * * 
#       * * 
#         *
# space = 0 
# for i in range(5):
#     for j in range(5):
#         if(j+1<=space):
#             print(" ",end=" ")
#         else:
#             print("*",end=" ")
#     space += 1
#     print()

#         * 
#       * * 
#     * * * 
#   * * * * 
# * * * * *
# space = 4
# for i in range(1,6):
#     for j in range(1,6):
#         if(space>=j):
#             print(" ",end=" ")
#         else:
#             print("*",end=" ")
#     space -= 1
#     print()


# * 
# * * 
# * * * 
# * * * * 
# * * * * * 
# * * * * 
# * * * 
# * * 
# * 
# for i in range(1,10):
#     if(i<=5):
#         for j in range(i):
#             print("*",end=" ")
#     else:
#         for j in range(9-i+1):
#             print("*",end=" ")
#     print()


#         * 
#       * * 
#     * * * 
#   * * * * 
# * * * * * 
#   * * * * 
#     * * * 
#       * * 
#         *
# space = 4
# for i in range(1,10):
#     if(i<=5):
#         for j in range(1,6):
#             if(j<=space):
#                 print(" ",end=" ")
#             else:
#                 print("*",end=" ")
#         space -= 1
#     if(space == -1):
#         space = 2
#     if(i>5):
#         for j in range(1,6):
#             if(j>=space):
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#         space += 1
#     print()


#         * 
#       * * * 
#     * * * * * 
#   * * * * * * * 
# * * * * * * * * * 
# star = 1
# space = 4
# for i in range(1,6):
#     for j in range(1,6):
#         if(j<=space):
#             print(" ",end=" ")
#         else:
#             for k in range(1,star+1):
#                 print("*",end=" ")
#             break
#     space -= 1
#     star += 2
#     print()
   
     
# * * * * * * * * * 
#   * * * * * * * 
#     * * * * * 
#       * * * 
#         * 
# space = 0
# star = 9
# for i in range(1,6):
#     for j in range(1,star+1):
#         if(j<=space):
#             print(" ",end=" ")
#         else:
#             print("*",end=" ")
#     star -= 1
#     space += 1
#     print()

#         * 
#       * * * 
#     * * * * * 
#   * * * * * * * 
# * * * * * * * * * 
#   * * * * * * * 
#     * * * * * 
#       * * * 
#         * 
# space = 4
# star = 1
# for i in range(1,10):
#     if(i<=5):
#         for j in range(1,6):
#             if(j<=space):
#                 print(" ",end=" ")
#             else:
#                 for k in range(1,star+1):
#                     print("*",end=" ")
#                 break
#         space -= 1
#         star += 2
#     else:
#         if(space == -1):
#             space = 1
#             star = 7
#         for j in range(1,6):
#             if(j<=space):
#                 print(" ",end=" ")
#             else:
#                 for k in range(1,star+1):
#                     print("*",end=" ")
#                 break
#         space += 1
#         star -= 2
#     print()



