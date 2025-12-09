#class BankAccount:
    # private balance
    # deposit()
    # withdraw()
    # check_balance()
"""
Conditions:

1; balance private hona chahiye → __balance
2; Deposit me negative amount allow na ho
3; Withdraw me overdraft allow na ho
4; Sirf methods se access ho

"""

class BankAccount:
    bank_name = "Bank Al Habib"

    def __init__(self, balance):
        self.__balance = balance   # PRIVATE attribute

    def deposit(self, amount):
        if amount < 1000 or amount > 5000000:
            print("Deposit must be between 1000 and 5,000,000.")
            return

        self.__balance += amount
        print(f"Deposited {amount}. New Balance: {self.__balance}")

    def withdraw(self, amount):
        if amount < 500 or amount > 50000:
            print("Withdraw must be between 500 and 50,000.")
            return

        if amount > self.__balance:
            print(f"Insufficient balance! Current Balance: {self.__balance}")
            return

        self.__balance -= amount
        print(f"Withdrew {amount}. New Balance: {self.__balance}")

    def check_balance(self):
        print(f"Current Balance: {self.__balance}")

acc1 = BankAccount(50000)
acc1.deposit(20000)
acc1.withdraw(1000)
acc1.__balance()