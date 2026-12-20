# nested dic

student = {
    "name" : "Hrsh",
    "score" : {
        "chem" : 98,
        "phy" : 97,
        "math" : 95
    }
}

print(student)
print(student["score"])
print("maths marks : ",student["score"]["math"])