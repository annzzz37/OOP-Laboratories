class BankAccount:
    def __init__(self, owner, password, balance=0, overdraft_limit=0, interest_rate=0.01):
        self.__owner = owner
        self.__password = password
        self.__balance = balance
        self.__overdraft_limit = overdraft_limit
        self.__interest_rate = interest_rate
        self.__transaction_history = []

    def authenticate(self, password):
        return self.__password == password

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transaction_history.append(f"Deposited Php{amount}")
            print(f"{self.owner}: Deposited Php{amount}. New balance is Php{self.balance}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= self.balance + self.overdraft_limit:
            self.balance -= amount
            self.transaction_history.append(f"Withdrew Php{amount}")
            print(f"{self.owner}: Withdrew Php{amount}. New balance is Php{self.balance}.")
        else:
            print("Withdrawal exceeds overdraft limit.")

    def get_balance(self):
        print(f"{self.owner}: Current balance is Php{self.balance}.")
        return self.balance

    def apply_interest(self):
        if self.balance > 0:
            interest = self.balance * self.interest_rate
            self.balance += interest
            self.transaction_history.append(f"Interest applied: Php{interest:.2f}")
            print(f"{self.owner}: Interest of Php{interest:.2f} applied. New balance is Php{self.balance:.2f}.")
        else:
            print("No interest applied on negative or zero balance.")

    def show_transaction_history(self):
        print(f"{self.owner}: Transaction History:")
        for transaction in self.transaction_history:
            print(f"- {transaction}")
    
    #Getter for balance
    @property
    def balance(self):
        return self.__balance
    
    #Setter for balance
    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Balance must be positive")

    #Getter for interest rate
    @property
    def interest_rate(self):
        return self.__interest_rate

    #Setter for interest rate
    @interest_rate.setter
    def interest_rate(self, rate):
        self.__interest_rate = rate

    #Getter for owner
    @property
    def owner(self):
        return self.__owner
    
    #Setter for owner
    @owner.setter
    def owner(self, new_owner):
        self.__owner = new_owner
      
    #Getter for password
    def get_password(self):
        return self.__password
        
    #Setter for password
    def set_password(self, old_password, new_password):
        if old_password == self.__password:
            self.__password = new_password
            print("New password updated.")
        else:
            return "Old password is incorrect."
   
        
    #Getter for transaction history
    @property
    def transaction_history(self):
        return self.__transaction_history
    
    #Setter for transaction history
    def add_transaction(self, new_transaction):
        self.__transaction_history.append(new_transaction)
    


class Bank:
    def __init__(self):
        self.__accounts = {}

    def create_account(self, owner, password, balance=0, overdraft_limit=0, interest_rate=0.01):
        if owner in self.__accounts:
            print("Account already exists for this owner.")
            return
        self.__accounts[owner] = BankAccount(owner, password, balance, overdraft_limit, interest_rate)
        print(f"Account created for {owner}.")

    def login(self, owner, password):
        account = self.__accounts.get(owner)
        if account and account.authenticate(password):
            print(f"Login successful for {owner}.")
            return account
        else:
            print("Invalid credentials.")
            return None

def main():
    bank = Bank()
    while True:
        print("\n=== Welcome to the Bank System ===")
        print("1. Create Account")
        print("2. Login")
        print("3. Quit")
        choice = input("Choose an option: ")

        if choice == "1":
            owner = input("Enter username: ")
            password = input("Enter password: ")
            balance = float(input("Initial balance: "))
            overdraft = float(input("Overdraft limit: "))
            interest = float(input("Interest rate (e.g. 0.05 for 5%): "))
            bank.create_account(owner, password, balance, overdraft, interest)

        elif choice == "2":
            owner = input("Enter username: ")
            password = input("Enter password: ")
            account = bank.login(owner, password)
            if account:
                while True:
                    print(f"\n--- {owner}'s Menu ---")
                    print("1. Deposit")
                    print("2. Withdraw")
                    print("3. Check Balance")
                    print("4. Apply Interest")
                    print("5. View Transaction History")
                    print("6. Logout")
                    action = input("Select action: ")

                    if action == "1":
                        amount = float(input("Amount to deposit: "))
                        account.deposit(amount)
                    elif action == "2":
                        amount = float(input("Amount to withdraw: "))
                        account.withdraw(amount)
                    elif action == "3":
                        account.get_balance()
                    elif action == "4":
                        account.apply_interest()
                    elif action == "5":
                        account.show_transaction_history()
                    elif action == "6":
                        print("Logging out...")
                        break
                    else:
                        print("Invalid option.")
        elif choice == "3":
            print("Exiting the bank system. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()