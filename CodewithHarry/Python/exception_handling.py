

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))


    a / b
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError:
    print("Invalid Input")
else:
    print(a/b)
finally:
    print("Calculation  Completed!")