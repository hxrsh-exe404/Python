student = {
    "name" : "Hrsh",
    "score" : {
        "chem" : 98,
        "phy" : 97,
        "math" : 95
    }
}

print(student)

print("keys : ",student.keys())           # outer layer keys not nested one 
print("keys in list : ",list(student.keys()))     # typecast dic key into list 


print(len(list(student.keys())))            # cal len with layering

print("vlue :",student.values())
print("vlue in list : ",list(student.values()))

print("all pairs :",student.items())
pair = list(student.items())
print(pair[0])


print(student["name"])
print(student.get("name"))      # if not exist then print none


new_dic = {"city" : "delhi"}            # no duplicate vlue allow
student.update(new_dic)
print(student)


