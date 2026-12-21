# creating class
class Studnet :
    
    college_name = "ABC College"                    # store only in one-time
    name = "anonymous"                              # class attribute
    def __init__(self, name, marks):
        self.name = name                            # obj attribute > class attribute
        self.marks = marks
        print("adding new student in Database..")
    



# creating object (instance)
s1 = Studnet("Hxrsh", 97)
print("Name :", s1.name,"\tMarks :", s1.marks)


s2 = Studnet("Esa", 88)
print("Name :",s2.name,"\tMarks :", s2.marks, "\tCollege Name :", s2.college_name)  # Student.college_name  --> also valid