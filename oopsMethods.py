# Methods are functions that belong to objects

# class --> data (attributes) , methods


class Studnet :
    
    college_name = "ABC College"                    # store only in one-time
    name = "anonymous"                              # class attribute
    def __init__(self, name, marks):
        self.name = name                            # obj attribute > class attribute
        self.marks = marks
        print("adding new student in Database..")

    def welcome(self):
        print("Welcome student, ", self.name)

    def get_marks(self):
        return self.marks



# creating object (instance)
s1 = Studnet("Hxrsh", 97)
s1.welcome()
print("Marks :",s1.get_marks())
#print("Name :", s1.name,"\tMarks :", s1.marks)