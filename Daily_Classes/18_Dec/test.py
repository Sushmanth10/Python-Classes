x = [4,3,1,2]
for j in range(0,3):
    for i in range(0,3):
        if(x[i]>x[i+1]):
            x[i],x[i+1]=x[i+1],x[i]
            # print(x)
print(x)