class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        self.__balance+=amount
    def withdraw(self,amount):
        if amount<=self.__balance:
            self.__balance-=amount
        else:
            print("Insufficient Balance")

    def get_balance(self):
        return self.__balance

a=BankAccount(10000)
a.deposit(500)
a.deposit(1000)
a.withdraw(1500)
print(a.get_balance())