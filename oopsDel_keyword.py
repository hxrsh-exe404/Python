# used to delete object properties or object itself

class Student:
    def __init__(self, name):
        self.name = name

s1 = Student("Hxrsh")
print(s1.name)
del s1.name          # deleted
print(s1.name)