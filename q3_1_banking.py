# Name: Tanisha Urkude
# Roll No: RU-25-11518
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application
import datetime


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0  # percent per annum

    def __init__(self, account_number, holder, balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be exactly 10 digits.")
        self._account_number = account_number
        self.holder = holder
        self.__balance = float(balance)
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", balance)

    def _log(self, kind, amount):
        t = datetime.datetime.now().strftime("%H:%M:%S")
        self.history.append(f"{t} | {kind:<12} | {amount:>10.2f} | bal {self.__balance:.2f}")

    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:  # overdraft protection
            raise ValueError(f"Insufficient funds (balance {self.__balance:.2f}).")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = self.history[-1].replace("WITHDRAW", "TRANSFER-OUT")
        other.history[-1] = other.history[-1].replace("DEPOSIT", "TRANSFER-IN")

    def yearly_interest(self):
        return self.__balance * BankAccount.interest_rate / 100

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(num):
        return isinstance(num, str) and num.isdigit() and len(num) == 10

    def __str__(self):
        return f"{self._account_number} | {self.holder:<12} | Rs.{self.__balance:,.2f}"


accounts = {}


def get_acc(prompt):
    num = input(prompt).strip()
    if num not in accounts:
        raise KeyError("Account not found.")
    return accounts[num]


while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Statement "
          "6.Set interest rate 7.List all 0.Exit")
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            num = input("New 10-digit account number: ").strip()
            if num in accounts:
                raise ValueError("Account already exists.")
            name = input("Holder name: ").strip()
            bal = float(input("Opening balance: "))
            accounts[num] = BankAccount(num, name, bal)
            print("Account created.")
        elif ch == "2":
            get_acc("Account no: ").deposit(float(input("Amount: ")))
            print("Deposited.")
        elif ch == "3":
            get_acc("Account no: ").withdraw(float(input("Amount: ")))
            print("Withdrawn.")
        elif ch == "4":
            src = get_acc("From account: ")
            dst = get_acc("To account: ")
            src.transfer(dst, float(input("Amount: ")))
            print("Transfer complete.")
        elif ch == "5":
            a = get_acc("Account no: ")
            print(a)
            for line in a.history:
                print("  ", line)
            print(f"   Yearly interest @ {BankAccount.interest_rate}%: {a.yearly_interest():.2f}")
        elif ch == "6":
            BankAccount.set_interest_rate(float(input("New rate (%): ")))
            print("Interest rate updated to", BankAccount.interest_rate)
        elif ch == "7":
            for a in accounts.values():
                print(a)
            print("Total accounts:", BankAccount.total_accounts)
        elif ch == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")
    except (ValueError, KeyError) as e:
        print("Error:", e)
