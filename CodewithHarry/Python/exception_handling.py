import matplotlib as plt

# try:
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))


#     a / b
# except ZeroDivisionError:
#     print("Cannot divide by zero!")
# except ValueError:
#     print("Invalid Input")
# else:
#     print(a/b)
# finally:
#     print("Calculation  Completed!")

marks = [40, 45, 50, 55, 60, 65, 70, 75, 80, 85]

plt.hist(marks, bins=5)

plt.show()

# Dictionary Methods
'''
Its similar to that of sets. It has methods such  as update(), clear(), pop(), popitem(), del etc.
'''