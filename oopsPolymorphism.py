# operator overloading --> when the same operator is allowed to have differernt meaning according to the context
'''
print(1+2) # sum
print(type(1))

print("hxrsh" + " esa")  # concatenate
print(type("hxrsh"))

print([1,2,3] + [4,5,6])    # merge two list
print(type([1,2,3]))

'''


'''
Dunder Function 
a+b --> a.__add__(b)
a-b --> a.__sub__(b)
a*b --> a.__mul____(b)
a/b --> a.__truediv____(b)
a%b --> a.__mod____(b)

'''

'''
class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(self.real, "i +", self.img, "j")

    def add(self, num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)


num1 = Complex(1, 3)
num1.showNumber()

num2 = Complex(4, 6)
num2.showNumber()

print("----------")

num3 = num1.add(num2)           # cant used it num1 + num2 bcz there is no logic for sum complex number so use dunder function 
num3.showNumber()

'''

class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(self.real, "i +", self.img, "j")

    def __add__(self, num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)

    def __sub__(self, num2):
        newReal = self.real - num2.real
        newImg = self.img - num2.img
        return Complex(newReal, newImg)
    


num1 = Complex(1, 3)
num1.showNumber()

num2 = Complex(4, 6)
num2.showNumber()

print("----------")

num3 = num1 + num2              # now we cn like tht a+b
num3.showNumber()  
print("----------")       
num3 = num1 - num2
num3.showNumber()