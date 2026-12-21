
class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

    # debit method
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited")
        print("Total balance =", self.get_balance(),"\n")

    # credit method
    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "was credited")
        print("Total balance =", self.get_balance(),"\n")

    # final balance
    def get_balance(self):
        return self.balance


acc1 = Account(10000, 1235)

acc1.debit(1000)
acc1.credit(500)
acc1.credit(40000)


print("Balance :", acc1.balance)
print("Account Number :", acc1.account_no)
