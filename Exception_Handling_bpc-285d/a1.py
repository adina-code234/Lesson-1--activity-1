try:
    num1 = int(input("Enter thr first number: "))
    num2 = int(input("Enter thr second number: "))
    result = num1/num2
    print("Result is", result)

except ZeroDivisionError:
    print("ZeroDivisionError is Error" )
except ValueError:
    print("Please enter valid whole numbers")
except:
    print("Wrong input")
else:
    print("No exception")
finally:
    print("This will execute no matter what")
