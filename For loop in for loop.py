#program for demonstrating for loop in for loop:
for i in range(1,6):#Outer loop
    print("-"*50)
    print("Val of i-outer loop=",i)
    print("-"*50)
    for j in range(1,4):# inner loop
        print("Val of j-inner loop=",j)
    else:
        print("I am out of inner loop")
else:
    print("I am out of outer loop")