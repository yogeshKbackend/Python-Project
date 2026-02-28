class BankAccount:

    def __init__(self, account_number, account_holder, balance=0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance


    def deposit(self, amount):

        if amount <= 0:
            raise Exception("Amount must be positive")

        self.balance += amount

        print("Deposited:", amount)


    def withdraw(self, amount):

        if amount > self.balance:
            raise Exception("Insufficient balance")

        self.balance -= amount

        print("Withdrawn:", amount)


    def get_balance(self):

        return self.balance