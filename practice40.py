def check_for_word(word):
    with open("Python/practice37.txt", "r") as f:  
        data = f.read()
        if(data.find(word) != -1):
            print("Found")
        else:
            print("not Found")

check_for_word("learning")


def check_for_line(word):
    data = True
    line_no = 1
    with open("Python/practice37.txt", "r") as f:
        while data:
            data = f.readline()
            if(word in data):
                print(line_no)
            line_no +=1
    return -1


check_for_line("programming")