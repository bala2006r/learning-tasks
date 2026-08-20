from bank.exceptions import InsufficientFundsError


class BankAccount:

    def __init__(self, account_no, name, password, balance):
        self.account_no = account_no
        self.name = name
        self.password = password
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Enter a valid amount")

        self.balance += amount
        print("Amount deposited successfully")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Enter a valid amount")

        if amount > self.balance:
            raise InsufficientFundsError("Not enough balance")

        self.balance -= amount
        print("Amount withdrawn successfully")

    def show_balance(self):
        print("\nAccount No:", self.account_no)
        print("Name:", self.name)
        print("Balance: ₹", self.balance)


def transfer(sender, receiver, amount):

    if amount <= 0:
        raise ValueError("Enter a valid amount")

    if amount > sender.balance:
        raise InsufficientFundsError("Not enough balance")

    sender.balance -= amount
    receiver.balance += amount

    print("Money transferred successfully")