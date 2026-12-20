def sum_n(n):
    if(n==1):
        return 1
    sum = n + sum_n(n-1)
    return sum

print(sum_n(5))