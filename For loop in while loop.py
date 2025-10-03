#program for demonstrating for loop in while loop
i=1
while (i<=5):#outer loop
    print("_"*50)
    print("Val of i-outer loop=",i)
    print("-"*50)
    for j in range(3,0,-1):#inner loop
        print("Val of j-inner loop=",j)
    else:
        i=i+1
        print("Now i am out of inner loop")
else:
    print(" i am out of outer loop")

