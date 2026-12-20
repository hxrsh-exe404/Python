#def cal_prod(a=10,b=20):            # default parameter
def cal_prod(a,b=1):                 # first one can nt be a default
    print(a*b)
    return a*b

cal_prod(2)                           # passing 1 value anothere is default