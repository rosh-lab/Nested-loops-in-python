#program for generating list of prime numbers within given range:
n=int(input("Enter the range in which prime numbers to display:"))
if(n<=1):
    print("{} is invalid input".format(n))
else:
    print("________________________")
    print("List of prime numbers:")
    print("______________________")
    nop=0
    for num in range(2,n+1):#Outer loop supply numbers
        res=True
        for i in range(2,num):
            if (num%i==0):
                res=False
                break
        if(res):
            print(num)
            nop=nop+1
    else:
        print("Number of primes within {} range={}".format(n,nop))
