#program
#INPUT:Taken from functional call
#processor:Done in function body
#oUTPUT: Displayed in function body
def sumop(k,v):
    r=k+v
    print("sum({},{})={}".format(k,v,r))
 #main program
 #get two values from kbd
k=float(input("Enter first value:"))
v=float(input("Enter second value:"))
sumop(k,v)# function call