# name = "shradha"
# age = 23
# price = 25.99
# age2 = age

# # print(name)
# # print(age)
# # print(price)

# print("My name is " + name + " and I am " + str(age) + " years old. The price is $" + str(price) + ".")
# print(age2)

# name1 = "jk"
# name2 = 'jk'
# name3 = '''jk'''

# print(name1)
# print(name2)
# print(name3)

# age = 17
# old = False
# a = None

# print(type(age))
# print(type(old))
# print(type(a))

# a = 2
# b = 5
# sum  = a + b
# print(sum)
# print(a + b)

# Arithematic  operatiors

# a = 2
# b = 5

# print(a + b) # Addition
# print(a - b) # Subtraction
# print(a * b) # Multiplication
# print(a / b) # Division,  always returns float
# print(a % b) # Modulus, returns remainder
# print(a ** b) # Exponent, a raised to the power of b
# print(a // b) # Floor division, returns the largest integer less than or equal to the result (decimal ke baad ka part hata deta hai)

# Relational Operators
# a = 50
# b = 20

# print(a == b) #False
# print(a != b) #True
# print(a > b) #True 
# print(a < b) #False
# print(a >= b) #True
# print(a <= b) #False

# Assignment Operators
num = 10
# num = num  + 10 
# num += 10 #10+10 = 20
# num -= 10 # 0
# num *= 10 #100
# num /= 10 #1
# num %= 10 #0
# num **= 10 # 10^10 = 10000000000


# logical Operators
# a = 5
# b = 2
# print(not False) #True
# print(not True) #False
# print(not a > b) #False

# val1 = False
# val2 = False

# print("AND operator: ", val1 and val2) #False
# print("OR operator: ", val1 or val2) #True

# Type Conversion(Automatic)
# a = 2
# b = 4.25
# sum1 = a + b
# print(sum)

# c = "2"
# d = 4.25
# sum2 = c + d #Error, cannot add string and float
# print(sum2)

# Type Conversion(Manual)
# a,b = 1, "2"
# c = int(b) # connvrts the data type of b  from  string  to integer
# sum3 = a + c
# print(sum3)

# a = 3.14
# print(type(a)) # <class 'float'>
# a = str((a))
# print(type(a)) # <class 'str'>

#input() function
# name  = input("Enter  your name: ")
# print("Welcome! ", name)

val = input(("Enter any value: ")) #int() function  convers  any  data type to string by  default.
print(type(val))