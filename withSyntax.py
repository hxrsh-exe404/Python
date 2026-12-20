with open("Python/sample.txt", "r") as f:
    data = f.read()
    print(data)

with open("Python/sample.txt", "w") as f:
    f.write("Error")
    print(data)