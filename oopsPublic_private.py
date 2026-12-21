class Account:
    def __init__(self, acc_no, acc_pass):
        self.account_no = acc_no
        self.__account_pass = acc_pass          # by (__) its become private cnt able to access esly outisde the class

    def reset_pass(self):
        print(self.__account_pass)          # inside the class



acc1 = Account("1234", "a#@!@")
print(acc1.account_no)
#print(acc1.account_pass)                    # outside the class
print(acc1.reset_pass())                     # inside the class
    