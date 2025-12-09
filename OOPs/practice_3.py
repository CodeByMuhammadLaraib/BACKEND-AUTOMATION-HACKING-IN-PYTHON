"""Create Account class with 2 attributes, Balance, and Account number,
   Create methods for debit, credit and printing the balance"""

class Account:
    bankName = "Al Habib Bank LTD"

    def __init__(self, balance, accountNo):
        self.balance = balance
        self.accountNo = accountNo

    def debit(self, amount):
        self.balance -= amount
        print(f"{amount} is debited")

    def credit(self, amount):
        self.balance += amount 
        print(f"{amount} is credited.")       
        pass

    def printing_balance(self):
        return f"Remaing Balance: {self.balance}"



acc1 = Account(10000, 324543)
print(f"ACCOUNT NO: {acc1.accountNo}\nCURRENT BALANCE: {acc1.balance}")

acc1.debit(5000)
