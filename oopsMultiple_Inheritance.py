# when one class(child/derived) derives the properties & methods of another class(parent/base)
# single inheritance --> Base(parent) to Derived(child)
# multi-level inheritance --> Base(parent) to Derived(parent/child) to Derived(child) ....
# multiple inheritance --> Base_1(parent 1) & Base_2(parent 2)... to Derived(child)



class A:
    varA = "Welcome to class A"

class B:
    varB = "Welcome to class B"

class C(A,B):
    varC = "Welcome to class C"

c1 = C()
print(c1.varC)
print(c1.varA)
print(c1.varB)