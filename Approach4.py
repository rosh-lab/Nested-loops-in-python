#INPUT:Taken inside of function body
#processor:Done in function body
#oUTPUT: function call
def sumop():
    # take input
    a=float(input("Enter first value:"))
    b=float(input("Enter second value:"))
    #process
    c=a+b
    #Give result back to function call
    return a,b,c
#main program
k,v,r=sumop()#function call with multiline assignment
print("sum({},{}={})".format(k,v,r))
print("_________________OR____________________")
res=sumop()#function call with single line assignment
#here res is object of class tuple
print("sum({},{}={})".format(res[0],res[1],res[2]))
print("_________________OR____________________")
print("sum({},{}={})".format(res[-3],res[-2],res[-1]))