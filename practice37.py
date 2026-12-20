with open("Python/practice37.txt", "w") as f:
    f.write("Hi everyone\nwe are learning File I/O\nusing Java.\nI like programming in Java")
    f.close()
with open("Python/practice37.txt", "r") as f:  
    data = f.read()  
    print(data)
    f.close()