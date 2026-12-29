# marks = [3, 5, 9, "Harry", True]
# print(marks)
# print(type(marks))
# print(marks[0])
# print(marks[1])
# print(marks[2])
# print(marks[3])
# print(marks[4])

# print(marks[-3]) # Negative indexing 
# print(marks[len(marks) - 3])
# print(marks[5-3])
# print(marks[2])

# if 6 in marks:
#     print("Yes")
# else:
#     print("No")

# same thing applies for strings 
# if "Ha" in "Harry":
#     print("Yes")
# else:
#     print("No")

#List comprehension

# lst = [i for i in range(4)]
# print()

# lst = [i*i for i in  range(10) if i%2==0]
# print(lst)

# List methods
l = [11, 45, 1, 2, 4, 6, 1, 1]
# l.append(7)
# l.sort()
# l.sort(reverse=True)
# l.reverse()
# l.index()

# copying a list. 
# m = l
# m[0] = 0
# print(l) #This changes the list itself, hence it is not recommended and shall only be used  when  we knoww what we  are doing.
m = l.copy() #creates a copy of  the  list and  the  changes that we will make in it won't affect the  original list
m[0] = 0
print(m)
print(l)
n = [900, 1000, 1100]
l.insert(1, 800)
l.extend(n) #makes changes to the list 'l'
print(l)
k = l + n #creates an entirely new list 'k'
print(k)
