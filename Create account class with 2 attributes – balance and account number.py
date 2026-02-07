class Account:
    def __init__(self, account_no, balance):
        self.account_no = account_no
        self.balance = balance

    def credit(self, amount):
        self.balance += amount
        print(f"Credited: {amount}. New Balance: {self.balance}")

    def debit(self, amount):
        if amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= amount
            print(f"Debited: {amount}. Remaining Balance: {self.balance}")

    def print_balance(self):
        print(f"Account No: {self.account_no} | Current Balance: {self.balance}")

# Usage
my_acc = Account(987654, 1000)
my_acc.credit(500)
my_acc.debit(200)
my_acc.print_balance()