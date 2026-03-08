### Functions for add,sub,mul,div:
def addition(a,b):
    print(f"\n The result is:{a} + {b} = {a + b}")

def subtraction(a,b):
    print(f"\nThe result is: {a} - {b} = {a - b}")
def multiply(a,b):
    print(f"\nThe result is: {a} * {b} = {a * b}")
def division(a,b):
    print(f"\nThe result is: {a} / {b} = {a / b}")

num1 = int(input("Enter the first number:"))
op = input("Enter the operator(+,-,*,/):")
num2 = int(input("Enter the second number:"))
#call the function using conditionals
if op=="+":
    addition(num1,num2)

elif op=="-":
    subtraction(num1,num2)

elif op=="*":
    multiply(num1,num2)

elif op=="/":
    division(num1,num2)
else:
    print("invalid input given...")