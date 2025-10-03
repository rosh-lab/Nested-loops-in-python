#program for geenerating mul tables for list of random numbers
lst=list()
while(True):
    value=input("Enter a number(press ! to stop):")
    if (value=="!"):
        break
    else:
        lst.append(int(value))
print("---------------")
print("list of elements=",lst)
print("-------------------")
# code for generating mul tables for list of random numbers2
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