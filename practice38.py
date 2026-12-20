with open("Python/practice37.txt", "r") as f:  
    data = f.read()  
    print(data)

print("\n")

new_data = data.replace("Java", "Python")
print(new_data)

with open("Python/practice37.txt", "w") as f:  
    f.write(new_data)