nums = (1,4,9,16,25,36,49,64,81,100)
index = 0
while(index <= len(nums)-1):
    print(nums[index])
    index+=1

print("\n")

find = 36
i = 0
while(i <= len(nums)-1):
    if(find == nums[i]):
        print("36 found at index : ", i)
    else:
        print("finding...")
    i+=1
