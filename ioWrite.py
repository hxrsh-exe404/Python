f = open("Python/demo.txt", "w")
f.write("I want to learn Java")
f.write("\n after tht nodeJs")
f.close()


f = open("Python/demo.txt", "r")
data =  f.read()
print(data)



# if file not exist then it create automatically 
f = open("Python/sample.txt", "w")      # also work as 'a'
f.close()