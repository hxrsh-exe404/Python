## range fun return a seq of no strting from 0 by default and increments by 1 by default and stop before a specified number 
 
# range (start? , stop, step?) --> ?optional


seq = range(5)
for i in seq:
    print(i)

print("\n")

for i in range(5):    # range (stop)
    print(i)

print("\n")

for i in range(2,10):    # range (start, stop)
    print(i)

print("\n")

for i in range(2,10,2):    # range (start, stop, step)
    print(i)



for i in range(2,101,2):
    print("even number :" , i)