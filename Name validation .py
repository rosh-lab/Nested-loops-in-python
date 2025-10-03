#program for name validations and its implementations
while(True):
    urname=input("Enter your name:")
    if(len(urname)==0):
        print("\t\tDon't enter space for name--try again")
    else:
        #Validation code for name
     words=urname.split()
    res="Valid"
    for word in words:
        if(not word.isalpha()):
            res="Invalid"
            break
    if(res=="Invalid"):
        print("{} is invalid name--try again".format(urname))
    elif(res=="Valid"):
        print("{} is valid name".format(urname))
        break






















