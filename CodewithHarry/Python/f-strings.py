# Traditional method
# letter = "Hello, my name is {} and I am from {}"
country = "India"
name = "Jayesh"
# print(letter.format(name, country))
# OR
# letter = "Hello, my name  is {0} and i am from {1}"
# print(letter.format(name, country))

#F-Strings
print(f"Hello, my name is {name} and i am from {country}")
#.2f limits the print function to print a floating point number up to 2 decimal places.
print(f"We use f-strings like this: Hello, my name is {{name}} and i am from {{country}}")