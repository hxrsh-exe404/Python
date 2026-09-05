# Arithmetic Operators
a=5
b=2
sum = a+b
print(sum)
print(a-b)
print(a*b)
print(a/b) #always in float
print(a%b) #remainder
print(a**b) #a^b

print("\n")

# Relational Operator
a=50
b=20
print(a==b)
print(a>=b)
print(a<=b)
print(a!=b)

print("\n")

# Assignment Operators
num=10
print("num : ",num)
num %= 10
print("num : ",num)
num = num + 10
print("num : ",num)
num += 10
print("num : ",num)
num -= 10
print("num : ",num)
num *= 10
print("num : ",num)
num /= 10
print("num : ",num)
num **= 10
print("num : ",num)

print("\n")

# Logical Operators --> and, or, not
a=50
b=30
print(not(a>b))
print(not False)
print(not True)

val1 = True
val2 = False
print("And Operatoe:", val1 and val2)
print("And Operatoe:", (a==b) and (a>b))
print("Or Operatoe:", val1 or val2)
print("Or Operatoe:", (a==b) or (a>b))