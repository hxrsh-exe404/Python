marks = {}

x=int(input("enter physics : "))
y=int(input("enter chemistry : "))
z=int(input("enter maths : "))


marks.update({"physics" : x})
marks.update({"chemistry" : y})
marks.update({"maths" : z})


print(marks)