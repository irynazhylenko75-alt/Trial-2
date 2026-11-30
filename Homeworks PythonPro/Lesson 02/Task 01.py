class BankAccount:
    def __init__(self, owner, account_number, balance: float = 0.0):
        self.owner = owner
        self.account_number = account_number
        if balance < 0:
            print("Initial balance cannot be negative")
            self._balance = 0.0
        else:
            self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            print(f"You cannot top up account {self.account_number} with a negative or zero amount.")
            return
        self._balance = self._balance + amount
        print(f"Account {self.account_number} has been topped up by {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            print("The withdrawal amount must be greater than 0.")
            return
        if amount > self._balance:
            print(f"Insufficient funds (available: {self._balance})")
            return
        self._balance = self._balance - amount
        print(f"Withdrawn {amount} from account {self.account_number}")

    def transfer(self, recipient_account, amount):
        if not isinstance(recipient_account, BankAccount):
            print("The recipient account must be an instance of BankAccount")
            return
        if self.account_number == recipient_account.account_number:
            print("It is not possible to transfer funds to the same account")
            return
        if amount <= 0:
            print("The transfer amount must be greater than 0")
            return
        if amount > self._balance:
            print("There are insufficient funds for the transfer.")
            return
        self._balance -= amount
        recipient_account._balance = recipient_account._balance + amount
        print(f"Transferred successfully {amount} from {self.account_number} to {recipient_account.account_number}")
      
    def __str__(self):
        return (f"Account {self.account_number} | "
                f"Account holder: {self.owner} | "
                f"Balance: {self._balance:.2f}")
      
    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.account_number == other.account_number

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self._balance < other._balance
      
class SavingsAccount(BankAccount):
    def __init__(self, owner, account_number, balance=0.0, interest_rate=0.0):
        super().__init__(owner, account_number, balance)
        self.interest_rate = float(interest_rate)

    def add_interest(self):
        interest = self._balance * (self.interest_rate / 100)
        self._balance = self._balance + interest
        print(f"[{self.account_number}] Interest accrued ({self.interest_rate}%): "
              f"+{interest:.2f}. New balance: {self._balance:.2f}.")
        return interest
       
class BusinessAccount(BankAccount):
    def __init__(self, owner, account_number, balance=0.0, credit_limit=0.0):
        super().__init__(owner, account_number, balance)
        self.credit_limit = float(credit_limit)

    def make_payment(self, amount):
        if amount <= 0:
            print("The payment amount must be greater than 0.")
            return
        available = self._balance + self.credit_limit
        if amount > available:
            print(f"Payment declined: insufficient funds and credit limit "
                  f"(available: {available:.2f})")
            return
        self._balance = self._balance - amount
        print(f"Payment of {amount} made from account {self.account_number}. "
              f"New balance: {self._balance:.2f}")
# --- Create accounts ---
acc1 = BankAccount("Iryna", "UA03", 1000)
acc2 = BankAccount("Pedro", "UA04", 500)
savings = SavingsAccount("Dolores", "UA05", 2000, interest_rate=5)
business = BusinessAccount("Scam LLC", "UA06", 800, credit_limit=1000)

print("=== Accounts ===")
for acc in (acc1, acc2, savings, business):
    print(acc)


print("\n=== Deposit ===")
acc1.deposit(200)


print("\n=== Withdraw ===")
acc2.withdraw(100)


print("\n=== Transfer ===")
acc1.transfer(acc2, 300)
print(acc1.balance, acc2.balance)


print("\n=== Interest ===")
savings.add_interest()


print("\n=== Business payment ===")
business.make_payment(1500)      
print(business.balance)


print("\n=== Comparison ===")
print("acc1 == acc2:", acc1 == acc2)
print("acc1 < acc2:", acc1 < acc2)
print("acc2 < acc1:", acc2 < acc1)
same_number = BankAccount("Other", "UA03", 5)
print("acc1 == same_number (same number):", acc1 == same_number)


print("\n=== Forbidden actions ===")
acc1.deposit(0)                  
acc1.deposit(-50)               
acc2.withdraw(10000)             
acc1.transfer(acc1, 100)         
acc1.transfer(acc2, 99999)       
business.make_payment(5000)      

try:
    acc1.balance = 1000000      
except AttributeError:
    print("Direct balance change is not allowed")


print("\n=== Final state ===")
for acc in (acc1, acc2, savings, business):
    print(acc)
      
      
          
       
     
         
        
       
  
            
      
    
