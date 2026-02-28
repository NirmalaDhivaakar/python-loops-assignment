# Take input from user
num1 = float(input("Enter First Number:"))
num2 = float(input("Enter Second Number:"))
operator = input("Enter operator (+,-,*,/):")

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

