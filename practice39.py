def check_for_word(word):
    with open("Python/practice37.txt", "r") as f:  
        data = f.read()
        if(data.find(word) != -1):
            print("Found")
        else:
            print("not Found")

check_for_word("learning")