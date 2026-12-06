print("ASSIGNMENT-2 CALCULATOR")

num1=int(input("Enter First Number:"))
num2=int(input("Enter Second Number"))

op=input("Enter the operator(+, -, *, /, //, %, **) :")

if op=="+":
     print(num1+num2)
elif op=="-":
     print(num1-num2)
elif op=="*":
     print(num1*num2)
elif op=="**":
     print(num1**num2)
elif op=="/":
     print(num1/num2)
elif op=="//":
     print(num1//num2)
elif op=="%":
     print(num1%num2)
else:
     print("invalid operator")

