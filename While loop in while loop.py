#program for demonstrating the while loop in while loop:
i=1
while (i<=5):#outer loop
    print("Val of i-outer loop=",i)
    j=1
    while (j<=5):#inner loop
        print("Val of j-inner loop=",j)
        j=j+1
    else:
        i=i+1
        print("I am out of inner loop")
else:
    print("I am out of outer loop")
