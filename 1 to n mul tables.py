#program for generating 1 to n multiplication tables where n is positive:
n=int(input("How many mul tables you want to generate:"))
if(n<=0):
    print("{} is invalid input".format(n))
else:
    for num  in range(1,n+1):# outer loop supply the number
        print("Mul table for={}".format(num))
        print("---------------------")
        for i in range (1,11):
            print("{}*{}={}".format(num,i,num*i))
        else:
            print("-----------------------")


