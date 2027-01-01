s = {1, 2, 3, 2}
print(s) #will  give {1, 2, 3} as items do not  repeat in a set. 

info = {"Carla", 19, False, 5.9, 19}
print(info)

# how  to create empty set
harry = set()

#Accessing set items
for i in info:
    print(i)


# Operations on  sets. 
# Union:
s1 = {1, 2, 5, 6}
s2 = {3, 6, 7}
print(s1.union(s2)) # gives out a new modified set as output
print(s1.update(s2)) # updates the set s1

# Intersection and intersection_update()

cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
cities3 = cities.intersection(cities2)
print(cities3)
print(cities.intersection_update(cities2))

# symetric_difference() and symetric_difference.update()
# gives out the elements present in  either of the sets but does not give out  commong  elements.

# Set Methods
# 1. isdisjoint() checks if items of given set are present in another  set
# 2. isuperset() 
# 3. issubset() 
# 4. add() adds a single item
# 5. update() adds multiple items
# 6. remove()/discard(): used to remove item. The  main difference  is that if we try  to  delete an  object  which  is not present  in  the list, remove() raises an  error  whereas discard() does not give an  error
# 7. pop(): removes and returns a random element from the set
# 8. del: deletes the  entire  set
# 9. clear(): does not delete the  set but rather  clears all the elements  in  a  set. 