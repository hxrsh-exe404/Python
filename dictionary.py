# dictionary --> word meaning pairs (key : value)
# there no order of dictionary
# mutable (chngeble) & dnt allow duplicate keys

info = {
    "key" : "value",
    "name" : "hxrsh",
    "learning" : "python",
    "languages" : ["C", "c++", "c#", "java"],           # store lists , tuples
    "topic" : ("dict", "set"),
    "age" : "23",                                       # list and dic are not used in LHS side
    "is_adult" : True,
    "marks" : 94.4,
    12 : 33                     # LHS --> a vlue tht cnt be chnge
}

print(info)
print(type(info))
print("name : ",info["name"])
print("age : ",info["age"])

info["name"] = "esha"           # overwrite 
print(info)

info["surname"] = "jain"
print(info)


null_dic = {}
print("null dictionary : ",null_dic)
null_dic["name"] = "Error"
print("null dictionary : ",null_dic)