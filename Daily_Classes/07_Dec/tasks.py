# * 
# * * 
# * * * 
# * * * * 
# * * * * * 
for i in range(1,6):
    for j in range(i):
        print("*",end=" ")
    print()

# * * * * * 
# * * * * 
# * * * 
# * * 
# * 
for i in range(5,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()

#         * 
#       * * 
#     * * * 
#   * * * * 
# * * * * * 
space = 4
for i in range(1,6):
    for j in range(1,6):
        if(j<=space):
            print(" ",end=" ")
        else:
            print("*",end=" ")
    print()
    space -= 1

# * * * * * 
#   * * * * 
#     * * * 
#       * * 
#         * 
space = 0
for i in range(1,6):
    for j in range(1,6):
        if(j<=space):
            print(" ",end=" ")
        else:
            print("*",end=" ")
    print()
    space +=1

#         * 
#       * * * 
#     * * * * * 
#   * * * * * * * 
# * * * * * * * * * 
space = 4
star = 2
for i in range(1,6):
    for j in range(1,6):
        if(j<=space):
            print(" ",end=" ")
        else:
            for k in range(1,star):
                print("*",end=" ")
            break
    print()
    star += 2
    space -= 1    