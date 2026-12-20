heroes = ["thor", "ironman", "captain america", "spiderman"]

#print(heroes[0], end=" ")
#print(heroes[1], end=" ")

def print_list(list):
    for item in list:
        print(item, end=" ")        # print elemts in single line by end=" " alredy it has h end="\n" in print function


print_list(heroes)

