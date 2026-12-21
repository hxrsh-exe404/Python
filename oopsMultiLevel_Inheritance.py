# when one class(child/derived) derives the properties & methods of another class(parent/base)
# single inheritance --> Base(parent) to Derived(child)
# multi-level inheritance --> Base(parent) to Derived(parent/child) to Derived(child) ....

class Car:
    @staticmethod
    def start():
        print("car started..")

    @staticmethod
    def stop():
        print("car stopped..")

class ToyotaCar(Car):
    def __init__(self, brand):
        self.brand = brand


class Fortuner(ToyotaCar):
    def __init__(self, type):
        self.type = type

car1 = Fortuner("diesel")
car1.start()
        