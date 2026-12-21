# A class method is bound to the class and receives the class as an implicit first argument 
# NOte --> static method cant access or modify class state and generally for utility


class Person:
    name = "anonymous"
    
#    def changeName(self, name):
#        self.name = name
        #Person.name = name                     1st way to chnege the class name
        #self.__class__.name = "Hxrsh"          2nd way


    @classmethod                                # another way 
    def changeName(cls, name):
        cls.name = name

p1 = Person()
p1.changeName("Hxrsh")
print(p1.name)
print(Person.name)




