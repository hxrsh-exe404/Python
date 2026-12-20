#only list is mutable , immutable --> tuple, string
list = [2,1,3]              # method doesn't return anything, but the string method return the new generated string 

list.append(4)              # add one element at the end
print("\nappend 4")
print(list)

list.sort()                 # sort in ascending order
print("\nsort in ascending")
print(list)

list.sort(reverse=True)     # sort in descending order
print("\nreverse in descending")
print(list)

list.reverse()              # reverse list  
print("\nreverse")
print(list)

list.insert(1,5)                # insert element at index
print("\ninsert 5 in 1st index")
print(list)

list.remove(1)               # remove first occurence of element
print("\nremove (first occurence) 1 from list")
print(list)

list.pop(3)               # remove from a particular index
print("\nremove from a particular index which is 3")
print(list)
