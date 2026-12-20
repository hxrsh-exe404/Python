count = 0
with open("Python/practice41.txt", "r") as f:
    data = f.read()
    

# first and simple method
    num = ""
    for i in range(len(data)):
        if(data[i] == ","):
            print(int(num))
            num =""
        else:
            num += data[i]

# second method

    nums = data.split(",")
    for val in nums:
        if(int(val)%2==0):
            count+=1
print("even numbers : ", count)