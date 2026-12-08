class Account: 
    
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance
        self.history=[]
    
    def deposit(self,amount):
        self.balance=self.balance+amount
        self.history.append(f"Deposit: +  {amount}" )
        return self.balance ,self.history
    
    def withdraw(self,amount):
        if  self.balance>=amount:
            self.balance=self.balance-amount
            self.history.append(f"withdraw: -  {amount}" )
        else:
            self.history.append('failed.withdrawal')
            raise ValueError('insufficient funds')
        return self.balance ,self.history

class SavingsAccount(Account):
    
    def __init__(self,owner,balance,):
        super().__init__(owner,balance,)
    
    def __str__(self):
        interest = self.balance + ( (self.balance) * 0.05)
        return (f'owner ={self.owner},balance = {self.balance},interest = 0.05 history => {self.history} ==> balance ={interest} ')
