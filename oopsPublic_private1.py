# Private attribute & method are meant to be used only within the class and are not accessible from outside the class


class Person:
    __name = "anonymous"

    def __hello(self):
        print("Hello person!")

    def welcome(self):
        self.__hello()


p1 = Person()
#print(p1.__name)
#print(p1.__hello())
print(p1.welcome())