def all_ele(list , index=0):
    if (index == len(list)):
        return 
    print(list[index])
    all_ele(list, index+1)

letter = ["a", "b", "c", "d"]

all_ele(letter, 0)
