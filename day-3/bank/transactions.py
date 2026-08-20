from bank.exceptions import (
    InvalidAmountError,
    InsufficientBalanceError
)


def deposit(account, amount):

    if amount <= 0:
        raise InvalidAmountError("Amount should be greater than zero")

    account.balance += amount


def withdraw(account, amount):

    if amount <= 0:
        raise InvalidAmountError("Amount should be greater than zero")

    if amount > account.balance:
        raise InsufficientBalanceError("Not enough balance")

    account.balance -= amount


def transfer(sender, receiver, amount):

    if amount <= 0:
        raise InvalidAmountError("Amount should be greater than zero")

    if amount > sender.balance:
        raise InsufficientBalanceError("Not enough balance")

    sender.balance -= amount
    receiver.balance += amount