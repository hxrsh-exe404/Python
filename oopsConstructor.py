# All classes have a function called _init_() , which is always executed when the object is being initiated.



# creating class
class Studnet :
    # default constructors
    def __init__(self):
            pass
    
    # parameterized constructors
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("adding new student in Database..")
    



# creating object (instance)
s1 = Studnet("Hxrsh", 97)
print("Name :", s1.name,"\tMarks :", s1.marks)


s2 = Studnet("Esa", 88)
print("Name :",s2.name,"\tMarks :", s2.marks)



# The self parameter is a reference to the current instance of the class
# and is used to access variables that belongs to the class.