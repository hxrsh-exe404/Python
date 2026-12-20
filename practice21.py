y=int(input("enter the no of multiplication tble : "))

count = 1
while (count<=10):
    ans = y*count
    print(f"{y} x {count} = {ans}")
    # f-string: Inserts variable values inside the string
    # {y} = Table number
    # {count} = Current multiplier
    # {ans} = Multiplication result
    count+=1