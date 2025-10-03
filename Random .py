#program for geenerating mul tables for list of random numbers
lst=[17,19,-7,8,25,0,33]
for num in lst:# supply the num from list outer loop
    if(num<=0):
        print("{} is invalid".format(num))
        continue
    print("------------------")
    print("Mul table for:{}".format(num))
    print("------------------------")
    for i in range (1,11):# inner loop
         print("\t\t{} * {} ={}".format(num,i,num*i))
    else:
       print("----------------")

