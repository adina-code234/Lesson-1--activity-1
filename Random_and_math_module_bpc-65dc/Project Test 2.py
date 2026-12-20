print("====Calculator====")
operation = input("Choose an operation (+, - , *, /): ")
num1 = int(input("Enter the 1st number: "))
num2 = int(input("Enter the 2nd number: "))
def add(a, b):
    try:
       return a + b
    except ValueError:
        print("Please Enter a valid number")

def subtract(a, b):
    try:
       return a - b
    except ValueError:
        print("Please Enter a valid number")
def multiply(a, b):
    try:
        return a * b
    except ValueError:
             print("Please Enter a valid number")
def divide(a, b):
    try:
       return a / b
    except ZeroDivisionError:
        print("Division by zero is not allowed") 
    except ValueError:
            print("Please Enter a valid number")
    
if operation == "+":
    print("Sum is: ", add(num1, num2))
elif operation == "-":
    print("Difference is: ", subtract(num1, num2))
elif operation == "*":
    print("Product is: ", multiply(num1, num2))
elif operation == "/":
    print("Divison is: ", divide(num1, num2))
else:
    print("Invalid operation!")



