value ={9,9.0}              # 9, 9.0 is same but 9, 9.26 is differ
print(value)

#first way -->
value ={9,"9.0"}
print(value)



# second way -->
value ={
    ("float",9.0),
    ("int",9)
}
print(value)

