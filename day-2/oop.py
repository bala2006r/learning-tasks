class InsufficientFundsError(Exception):
    pass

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

accounts = {
    "1001": BankAccount("1001", "Bala", "1234", 10000),
    "1002": BankAccount("1002", "Arun", "2345", 8000),
    "1003": BankAccount("1003", "Karthik", "3456", 5000)
}

account_no = input("Enter account number: ")

if account_no not in accounts:
    print("Account not found")

else:
    account = accounts[account_no]
    password = input("Enter password: ")

    if password != account.password:
        print("Wrong password")

    else:
        print("\nWelcome", account.name)

        while True:

            print("\n1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Transfer Money")
            print("5. Exit")

            choice = input("Choose an option: ")

            try:

                if choice == "1":
                    amount = float(input("Enter amount: "))
                    account.deposit(amount)

                elif choice == "2":
                    amount = float(input("Enter amount: "))
                    account.withdraw(amount)

                elif choice == "3":
                    account.show_balance()

                elif choice == "4":

                    receiver_no = input(
                        "Enter receiver account number: "
                    )

                    if receiver_no not in accounts:
                        print("Account not found")

                    elif receiver_no == account_no:
                        print("You cannot transfer to your own account")

                    else:
                        receiver = accounts[receiver_no]

                        print("Receiver:", receiver.name)

                        amount = float(
                            input("Enter amount to transfer: ")
                        )

                        confirm = input(
                            "Confirm transfer? (y/n): "
                        )

                        if confirm.lower() == "y":
                            transfer(account, receiver, amount)
                        else:
                            print("Transfer cancelled")

                elif choice == "5":
                    print("Thank you for using the bank")
                    break

                else:
                    print("Invalid choice")

            except ValueError as e:
                print("Error:", e)

            except InsufficientFundsError as e:
                print("Transaction failed:", e)