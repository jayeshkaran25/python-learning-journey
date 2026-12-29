tup = (1, 2, 76, 342, 32, "string")
# tup[0] = 0 will give error as tuples are immutable and  they do not support item assignment.
print(type(tup), tup)

if 342 in  tup:
    print("Yes")
else:
    print("No")

print(tup[1:4])

# Tuple Methods

countries = ("Spain", "Italy", "India", "England", "Germany")
temp = list(countries)
temp.append("Russia") #adds item
temp.pop(3) #removes item
temp[2] = "Finland" #change item
countries = tuple(temp)
print(countries)

#tuples can  be  concatinated the  same  as lists.