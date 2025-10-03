#Program for deciding whether the citizen is eligible to vote or not:
age=int(input("Enter the age of citizen:"))
if(age>=18):
    print("{} is eligible to vote.".format(age))
else:
    print("{} is NOT eligible to vote.".format(age))