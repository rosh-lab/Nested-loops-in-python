#program for demonstrating while loop in for loop
for i in range(1,6)[::-1]:# outer loop
    print("-"*50)
    print("Val of i-outer loop=",i)
    print("-"*50)
    j=3
    while (j>=1):#inner loop
        print("Val of j-inner loop=",j)
        j=j-1
    else:
        print("Val of j-inner loop=",j)
else:
    print("Val of i-outer loop=",i)
