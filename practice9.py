num1 = int(input("Enter a Fist Numebr : "))
num2 = int(input("Enter a Second Number : "))
num3 = int(input("Enter a Third Number : "))

if(num1>=num2 and num1>=num3):
    print("First is greatest number",num1)
elif(num2>=num3):
    print("Second is greatest number",num2)
else:
    print("Third is greatest number",num3)

