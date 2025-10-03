#For iterable object
def dispvalues(obj):
    print("type of obj=",type(obj))
    print("Number of values=",len(obj))
    print("_____________________________")
    if(type(obj) == dict):
        for key,value in obj.items():
            print("\t{}------->{}".format(key,value))
        else:
            for value in obj:
                print("\t{}".format(value))
                print("_________________________")

                #Main program
lst=[10,"ROSSUM",34.56,2+3j,True]
dispvalues(lst)#Function call taking list object
tpl=(100,"Travis",34.56,2+3j,True)
dispvalues(tpl)#Function call taking tuple object
st={10,20,30,40,50,60,70,80,90}
dispvalues(st)#Function call taking set object
dispvalues(())#function call taking empty tuple object
dispvalues([])#function call taking empty list object
dispvalues({})#function calltaking empty dict object
dispvalues(set())#Function call taking empty set object
print("____________________________________")
d={10:"PYTHON",20:"JAVA",30:"DJANGO",40:"HTML"}
dispvalues(d)
