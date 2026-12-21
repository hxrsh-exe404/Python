# Method tht dont use the self parameter (work at class level)


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @staticmethod       # decorator --> normal method to static method    
    def hello():
        print("hello")

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("Hi", self.name, "your avg score is : ", sum/3)    

s1 = Student("Hxrsh" , [97, 98, 95])
s1.get_avg()
s1.hello()

s1.name = "Esa"
s1.get_avg()



# Decorators allow us to wrap another function inorder to 
# extend the behaviour of the wrapped function, without permanently modifying it