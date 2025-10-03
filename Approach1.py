#finding sum of two numbers
#INPUT:Taken from  function call
#processor:Done in function body
#oUTPUT: function call
def sumop(a,b):# here a and b are called formal parameters
    c=a+b
    return c# here c is called local variable
#main program
print("type of sumop=",type(sumop))# type of sumop=<class'function'>
#get two values from kbd
k=float(input("Enter first value:"))
v=float(input("Enter second value:"))
res=sumop(k,v)# function call
print("sum({},{})={}".format(k,v,res))