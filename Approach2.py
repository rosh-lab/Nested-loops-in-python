#Same question
#Input:taken inside of function body
#processor:Done in function body
#output:displayed in function body 

def sumop():
    #take input
    a=float(input("Enter first value:"))
    b=float(input("Enter second value:"))
    #process
    c=a+b
    #display the result
    print("sum({},{})={}".format(a,b,c))
#main program
if __name__=="__main__":
    print("I am from main program")
    sumop()#Function call
