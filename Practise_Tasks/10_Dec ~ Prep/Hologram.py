# * * * * * 
# *       * 
# *       * 
# *       * 
# * * * * * 
# for i in range(1,6):
#     for j in range(1,6):
#         if(i==1 or i==5 or j==1 or j==5):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# * 
# * * 
# *   * 
# *     * 
# * * * * *
# for i in range(1,6):
#     for j in range(i):
#         if(j==0 or i==5 or j==i-1):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# * * * * * 
# *     * 
# *   * 
# * * 
# * 
# for i in range(5,0,-1):
#     for j in range(i):
#         if(i==5 or j==0 or j==i-1):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# * * * * * 
#   *     * 
#     *   * 
#       * * 
#         *
# space = 0
# for i in range(1,6):
#     for j in range(1,6):
#         if(j>space):
#             if(i==1 or j==i or j==5):
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#         else:
#             print(" ",end=" ")
#     space += 1
#     print()

#         * 
#         * 
#     *   * 
#       * * 
# * * * * * 
# space = 4
# for i in range(1,6):
#     for j in range(1,6):
#         if(j>=space+1):
#             if(j==i or j==5 or i==5):    
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#         else:
#             print(" ",end=" ")
#     space -= 1
#     print()




#         * 
#       * * 
#     *   * 
#   *     * 
# * * * * * 
# space = 4
# for i in range(1,6):
#     for j in range(1,6):
#         if(j>=space+1):
#             if(j==5 or i==5 or j==space+1):    
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#         else:
#             print(" ",end=" ")
#     space -= 1
#     print()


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
# star = 1
# for i in range(1,10):
#     if(i<=5):
#         for j in range(space):
#             print(" ",end=" ")
#         for a in range(star):
#             if(a==0 or a==star-1):
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#         space -= 1
#         star += 2
#     else:
#         if(space==-1):
#             space = 1
#             star = 7
#         for j in range(space):
#             print(" ",end=" ")
#         for a in range(star):
#             if(a == 0 or a==star-1):
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#         space += 1
#         star -= 2
#     print()


#         * 
#       *   * 
#     *       * 
#   *           * 
# * * * * * * * * *
# space = 4
# star = 1
# for i in range(1,6):
#     for j in range(1,6):
#         if(j<=space):
#             print(" ",end=" ")
#         else:
#             for k in range(star):
#                 if(k==0 or k==star-1 or i==5):
#                     print("*",end=" ")
#                 else:
#                     print(" ",end=" ")
#             break
#     space -= 1
#     star += 2
#     print()


# * * * * * * * * * 
#   *           * 
#     *       * 
#       *   * 
#         * 
# space = 0
# star = 9
# for i in range(1,6):
#     for j in range(1,6):
#         if(j<=space):
#             print(" ",end=" ")
#         else:
#             for k in range(star):
#                 if(k==0 or k==star-1 or i==1):
#                     print("*",end=" ")
#                 else:
#                     print(" ",end=" ")
#             break
#     space += 1
#     star -= 2
#     print()




# * 
# * * 
# *   * 
# *     * 
# *       * 
# *     * 
# *   * 
# * * 
# * 
# for i in range(1,10):
#     if(i<=5):
#         for j in range(i):
#             if(j==0 or j==i-1):
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#     else:
#         for j in range(10-i):
#             if(j==0 or j==(10-i)-1):
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#     print()


#         * 
#       * * 
#     *   * 
#   *     * 
# *       * 
#   *     * 
#     *   * 
#       * * 
#         *
# space = 4
# star = 1
# for i in range(1,10):
#     if(i<=5):
#         for j in range(1,6):
#             if(j<=space):
#                 print(" ",end=" ")
#             elif(j ==space+1 or j==5):
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#         space -= 1
#         star += 1
#         # print(space,star)
#     else:
#         if(space == -1):
#             space = 1
#             star = 4
#         for j in range(1,6):
#             if(j<=space):
#                 print(" ",end=" ")
#             elif(j ==space+1 or j==5):
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#         star -=1
#         space += 1
#     print()