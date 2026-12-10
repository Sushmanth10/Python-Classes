# # * 
# # * * 
# # * * * 
# # * * * * 
# # * * * * * 
# # * * * * 
# # * * * 
# # * * 
# # * 
# for i in range(1,10):
#     if(i<=5):
#         for j in range(i):
#             print("*",end=" ")
#     else:
#         for j in range(10-i):
#             print("*",end=" ")
#     print()

# #         * 
# #       * * 
# #     * * * 
# #   * * * * 
# # * * * * * 
# #   * * * * 
# #     * * * 
# #       * * 
# #         * 
# space = 4
# for i in range(1,10):
#     if(i<=5):
#         for j in range(1,6):
#             if(j<=space):
#                 print(" ",end=" ")
#                 # print(space,end="")
#             else:
#                 print("*",end=" ")
#                 # print(space,end=" ")
#         space -=1
#     else:
#         if(space==-1):
#             space += 2
#             # print(space)
#         for j in range(1,6):
#             if(j<=space):
#                 print(" ",end=" ")
#             else:
#                 print("*",end=" ")
#         space +=1
#     print()
# # print(space)


# # * * * * * * * * * 
# #   * * * * * * * 
# #     * * * * * 
# #       * * * 
# #         * 
# space = 0
# star = 9
# for i in range(1,6):
#     for j in range(1,star+1):
#         if(j<=space):
#             print(" ",end=" ")
#         else:
#             print("*",end=" ")
#     space += 1
#     star -= 1
#     print()

# #         * 
# #       * * * 
# #     * * * * * 
# #   * * * * * * * 
# # * * * * * * * * * 
# star=1
# space=4
# for i in range(1,6):
#     for j in range(1,6):
#         if(j<=space):
#             print(" ",end=" ")
#         else:
#             for k in range(1,star+1):
#                 print("*",end=" ")
#             break
#     print()
#     space -= 1
#     star += 2
    
# #         * 
# #       * * * 
# #     * * * * * 
# #   * * * * * * * 
# # * * * * * * * * * 
# #   * * * * * * * 
# #     * * * * * 
# #       * * * 
# #         * 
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
#         print()
#     else:
#         if(space==-1 and star ==11):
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
#         print()

# * 
# * * 
# *   * 
# *     * 
# * * * * *
# n = 0
# for i in range(1,6):
#     for j in range(i):
#         if(j==0 or j==n or i==5):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
#     n+=1

# patterm = 7 
# space = 1
# for i in range(1,)