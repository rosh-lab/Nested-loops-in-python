#program for calculating sum of two numbers :
#Approach 1 :
print("I am before function def..")
def sumop(k,v):#here k,v are called formal parameters:
    print("\t\t I am inside of function def.")
    r=k+v# here r is called local variables:
    return r
print("I am after function def..")
res=sumop(10,20)
#Function call
print("sum=",res)
print("_______________________________")
res=sumop(100,200)# function call
print("sum=",res)
