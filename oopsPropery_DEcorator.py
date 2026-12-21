'''
class Student:
    def __init__(self, phy, chem , maths):
        self.phy = phy
        self.chem = chem
        self.math = maths
        self.percetage = str((self.phy + self.chem + self.math)/3) + "%"

stu1 =  Student(98,99,93)
print(stu1.percetage)

stu1.phy = 86
print(stu1.phy)
print(stu1.percetage)            # not chnged problem 

'''


'''
class Student:
    def __init__(self, phy, chem , maths):
        self.phy = phy
        self.chem = chem
        self.math = maths
        self.percetage = str((self.phy + self.chem + self.math)/3) + "%"

    def calcPercentage(self):
            self.percetage = str((self.phy + self.chem + self.math)/3) + "%"


stu1 =  Student(98,99,93)
print(stu1.percetage)

stu1.phy = 86
print(stu1.phy)
stu1.calcPercentage()               # not it work but it has another way
print(stu1.percetage)            

'''



class Student:
    def __init__(self, phy, chem, maths):
        self.phy = phy
        self.chem = chem
        self.math = maths

    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math) / 3) + "%"


stu1 = Student(98, 99, 93)

print(stu1.percentage)

stu1.phy = 86
print(stu1.percentage)              # now its better
 