import datetime

class Account:
    def __init__(self, acc_number, acc_type, balance=0):
        self.acc_number = acc_number
        self.acc_type = acc_type
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.history.append((datetime.datetime.now(), f"Deposited {amount}"))
            print(f"Balance increased by {amount}. New balance: {self.balance}")  
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount > 0 and self.balance - amount >= 0:
            self.balance -= amount
            self.history.append((datetime.datetime.now(), f"Withdrew {amount}"))
            print(f"Balance decreased by {amount}. New balance: {self.balance}")
        else:
            print("Insufficient balance or invalid amount")

    def transfer(self, target_account, amount):
        if amount > 0 and self.balance - amount >= 0:
            self.balance -= amount
            target_account.balance += amount
            self.history.append((datetime.datetime.now(), f"Transferred {amount} to {target_account.acc_number}"))
            target_account.history.append((datetime.datetime.now(), f"Received {amount} from {self.acc_number}"))
            print(f"Transferred {amount} to {target_account.acc_number}. New balance: {self.balance}")
        else:
            print("Insufficient balance or invalid amount")

    def calculate_interest(self):
        if self.acc_type == "savings":
            interest = self.balance * 0.03
            self.balance += interest
            self.history.append((datetime.datetime.now(), f"Interest added {interest:.2f}"))
            print(f"Interest of {interest:.2f} added. New balance: {self.balance}")
        else:
            print("Interest only applies to savings accounts")

    def view_history(self):
        if not self.history:
            print("No transaction history.")
        else:
            for entry in self.history:
                print(entry[0].strftime("%Y-%m-%d %H:%M:%S"), "-", entry[1])

accounts = {}

def validate_acc_number(acc_number):
    return acc_number.isdigit() and len(acc_number) == 4

def create_account():
    acc_number = input("Enter account number (Ex. 1925): ")
    if not validate_acc_number(acc_number):
        print("Invalid. (Ex. 1925)")
        return
    acc_type = input("Enter account type (savings/checking): ").lower()
    if acc_type in ["savings", "checking"]:
        if acc_number not in accounts:
            accounts[acc_number] = Account(acc_number, acc_type)
            print("Account created successfully")
        else:
            print("Account number already exists")
    else:
        print("Invalid account type")

def deposit():
    acc_number = input("Enter account number (Ex. 1925): ")
    if not validate_acc_number(acc_number):
        print("Invalid. (Ex. 1925)")
        return
    amount = float(input("Enter amount to deposit: "))
    if acc_number in accounts:
        accounts[acc_number].deposit(amount)
    else:
        print("Account not found")

def withdraw():
    acc_number = input("Enter account number (Ex. 1925): ")
    if not validate_acc_number(acc_number):
        print("Invalid. (Ex. 1925)")
        return
    amount = float(input("Enter amount to withdraw: "))
    if acc_number in accounts:
        accounts[acc_number].withdraw(amount)
    else:
        print("Account not found")

def transfer():
    from_acc = input("Enter source account number (Ex. 1925): ")
    if not validate_acc_number(from_acc):
        print("Invalid. (Ex. 1925)")
        return
    to_acc = input("Enter target account number (Ex. 1925): ")
    if not validate_acc_number(to_acc):
        print("Invalid. (Ex. 1925)")
        return
    amount = float(input("Enter amount to transfer: "))
    if from_acc in accounts and to_acc in accounts:
        accounts[from_acc].transfer(accounts[to_acc], amount)
    else:
        print("One or both accounts not found")

def calculate_interest():
    acc_number = input("Enter account number (Ex. 1925): ")
    if not validate_acc_number(acc_number):
        print("Invalid. (Ex. 1925)")
        return
    if acc_number in accounts:
        accounts[acc_number].calculate_interest()
    else:
        print("Account not found")

def view_history():
    acc_number = input("Enter account number (Ex. 1925): ")
    if not validate_acc_number(acc_number):
        print("Invalid. (Ex. 1925)")
        return
    if acc_number in accounts:
        accounts[acc_number].view_history()
    else:
        print("Account not found")

while True:
    print("\nMenu:")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Calculate Interest")
    print("6. View History")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        transfer()
    elif choice == "5":
        calculate_interest()
    elif choice == "6":
        view_history()
    elif choice == "7":
        print("Exiting...")
        break
    else:
        print("Invalid choice")
