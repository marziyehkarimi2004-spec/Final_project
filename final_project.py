class BankAccount:

    def __init__(self, owner, balance, is_active = True):
        self.owner = owner
        self.is_active = is_active
        self._balance = 0
        self.balance = balance
        self._history = []

    #Balance getter
    @property
    def balance(self):
        return self._balance

    #Balance setter
    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("Account is blocked")

        if value < 0:
            raise ValueError("Balance cannot be negative")

        self._balance = value 

    #Deposit method
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    #Whithdraw method
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount
        self._history.append(f"Withdraw: {amount}") 

    #History getter
    @property
    def history (self):
        return self._history.copy()

    #Length Magic method
    def __len__(self):
        return len(self._history)

    #Getitem Magic method
    def __getitem__(self, index):
        return self._history[index]

    # String Magic Method
    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"

    # Repr Magic Method
    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    #Equality Magic method
    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        
        return self.balance == other.balance

    #Less than Magic method
    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        
        return self.balance < other.balance

    #Addition Magic method
    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = f"{self.owner} & {other.owner}"
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    #Iadd method
    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    #Close account method
    def close_account(self):
        self.is_active = False 

    #Float method
    def __float__(self):
        return float(self.balance)

    #Boolean method
    def __bool__(self):
        return self.is_active and self.balance != 0

def main():
    account = BankAccount("Marzi", 5000)
    print(account)
    account.deposit(2000)
    account.withdraw(1000)
    print("Current Balance:", account.balance)
    print("Transaction History:", account.history)
    print("Number of Transactions:", len(account))
    print("First Transaction:", account[0])

    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)

    account2 = BankAccount("Narges", 3000)
    print("Are accounts equal?", account == account2)
    print("Is account greater?", account > account2)

    account3 = account + account2
    print("New Account:", account3)
    account += 1000
    print("Balance after += 1000:", account.balance)
    print("Update Transaction History:", account.history)
    print("Account Representation:", repr(account))

    account.close_account()
    try:
        account.deposit(500)
    except ValueError as error:
        print("Error:", error)
    print("Float Balance:", float(account))

    if account:
        print("Account is active and has balance")
    else:
        print("Account is inactive or has zero balance")

if __name__ == "__main__":
    main()

