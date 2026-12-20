# sets --> mutble 
# set --> elements --> immutable

# set.add(elmnt) --> adds an element 
# set.remove(elmnt)  --> remove the ele
# set.clear()   --> empties the set
# set.pop()  --> removes a random value
# set1.union(set2) --> combine both set value and return new
# set1.intersection(set2) --> combine common value and return new



collection = set()
collection.add(1)
collection.add(2)
collection.add(2)
collection.add(3)
collection.add(4)
collection.add("hxrsh")
collection.add((1,2,3))
# collection.add([1,2,3]) --> cnt add list 
print("set : ",collection)

collection.remove(2)
print("remove 2 : ",collection)


print("pop random vlue : ",collection.pop())    # pop random value
print("pop random vlue : ",collection.pop())    # pop random value

print("len of set : ",len(collection))
collection.clear()
print("len of set after clear  : ",len(collection))



set1 = {1,2,3}
set2 = {3,4,5}
print("set 1 : ",set1)
print("set 2 : ",set2)

print("union of set1 and set2  ",set1.union(set2))          # give new set
print("set 1 after union : ",set1)
print("set 2 after union : ",set2)

print("intersection of set1 and set2", set1.intersection(set2))         # give new set 
print("set 1 after intersection : ",set1)
print("set 2 after intersection : ",set2)