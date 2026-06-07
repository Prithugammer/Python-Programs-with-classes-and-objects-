class BankAccount: 
    def __init__(self,name,account_number,balance=0):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def deposit(self,amount):
        self.balance = self.balance + amount 
        print(f'{amount} succesfully deposited')
    
    def withdraw(self,amount):
        if self.balance > amount:
            self.balance = self.balance - amount
            print(f'{amount} successfully withdrawn')
        else:
            print("Insufficient Balance")
    
    def get_balance(self):
        print(f'Hello , {self.name} you have {self.balance} in your bank account')
    
Accounts = ["Ramesh Thapa","A001", 5000,"Sunita Karki",  
            "A002", 0, "Bikash Rai","A003", 12000]

Ramesh = BankAccount('Ramesh Thapa','A001', 5000)
Sunita = BankAccount('Sunita Karki','A002', 0)
Bikash = BankAccount('Bikash Rai','A003', 12000)

Sunita.deposit(3000)
Bikash.withdraw(15000)
Ramesh.withdraw(2000)

Ramesh.get_balance()
Sunita.get_balance()
Bikash.get_balance()