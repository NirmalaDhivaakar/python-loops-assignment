# Take input from user
num1 = float(input("Enter First Number:"))
num2 = float(input("Enter Second Number:"))
operator = input("Enter operator (+,-,*,/):")

#define result first
result = None

#Perform calculation
if operator=="+":
    result=num1+num2
    print("Result=",result)

elif operator=="-":
    result=num1-num2
    print("Result=",result)

elif operator=="*":
    result=num1*num2
    print("Result=",result)

elif operator=="/":
    if num2 ==0:
        print("Error: Division by zero is not allowed.")
    else:
        result=num1/num2
        print("Result=", result)

else:
    print("Invalid operator. Please use +,-,*,/")

#Check if result is positive, negative or zero
if result is not None:
   if result >0:
    print("Positive")
   elif result <0:
    print("Negative")
   else: 
    print("Zero")