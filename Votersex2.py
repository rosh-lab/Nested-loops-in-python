#program for demonstrating whether the citizen is eligible to vote or not:
while(True):
    age=int(input("Enter age of citizen:"))
    if(age>=18) and (age<=100):
        print("{} is eligible to vote.".format(age))
        break
        print("{} is invalid age...Try again.".format(age))
