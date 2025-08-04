num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("choose operation (+, -, *, /): ")
if operation == '+' :
    result = num1 + num2
elif operation == '-' :
    result = num1 - num2
elif operation == '*':
    result = num1 * num2
elif operation == "/":
    result = num1 / num2
else:
    result = "invalid operation!"
print("The result is: ", result)
