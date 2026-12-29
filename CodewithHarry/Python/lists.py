marks = [3, 5, 9, "Harry", True]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[4])

print(marks[-3]) # Negative indexing 
print(marks[len(marks) - 3])
print(marks[5-3])
print(marks[2])

if 6 in marks:
    print("Yes")
else:
    print("No")

# same thing applies for strings 
# if "Ha" in "Harry":
#     print("Yes")
# else:
#     print("No")