#Take input
name = input("Enter your name :")

mark1 = float(input("Enter mark for subject 1 (0-100):"))
mark2 = float(input("Enter mark for subject 2 (0-100):"))
mark3 = float(input("Enter mark for subject 3 (0-100):"))

#Calculate Total
total=mark1+mark2+mark3

#calculate percentage
percentage=(total/300)*100

#Grade Logic
if percentage>=75:
    grade="A"
elif percentage>=60:
    grade="B"
elif percentage>=40:
    grade="C"
else :
    grade="F"

#output
print ("/n--- Result ---")
print (name)
print ("Total:", total, "/300")
print ("Percentage:", percentage, "%")
print ("Grade:", grade)