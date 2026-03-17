class MoneyNotEnoughError(Exception):
    pass


class PINCodeError(Exception):
    pass


class UnderageTransactionError(Exception):
    pass


class MoneyIsNegativeError(Exception):
    pass


pin, balance, age = input().split(', ')
balance = float(balance)
age = int(age)

while True:
    transaction = input().split("#")

    if transaction[0] == "End":
        break

    if age < 18:
        raise UnderageTransactionError("You must be 18 years or older to perform online transactions")

    if transaction[0] == "Send Money":
        money = float(transaction[1])
        current_pin = transaction[2]

        if age < 18:
            raise UnderageTransactionError("You must be 18 years or older to perform online transactions")

        if money > balance:
            raise MoneyNotEnoughError("Insufficient funds for the requested transaction")

        if current_pin != pin:
            raise PINCodeError("Invalid PIN code")

        balance -= money
        print(f"Successfully sent {money:.2f} money to a friend\nThere is {balance:.2f} money left in the bank account"
              )

    elif transaction[0] == "Receive Money":
        money = float(transaction[1])
        if money < 0:
            raise MoneyIsNegativeError("The amount of money cannot be a negative number")
        balance += money / 2
        print(f"{money / 2:.2f} money went straight into the bank account")
