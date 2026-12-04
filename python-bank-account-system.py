class BankAccount:
  def __init__(self,account_holder,balance = 0):
    self.account_holder = account_holder
    self.balance = balance
  def show_balance(self):
    print('Account Holder:',self.account_holder)
    print('Current Balance:',self.balance)
  def deposit(self,amount):
    self.balance += amount
    print (amount ,'Deposited Successfully.')
    print('Current Balance:',self.balance)
  def withdraw(self,amount):
    if self.balance < amount:
      print('Insufficient Balance!')
      print('Current Balance: ',self.balance)
    else:
      self.balance -= amount
      print (amount,'Withdrawal Successfully.')
      print('Current Balance: ',self.balance)
s1 = BankAccount('Nihal',10000)
s1.show_balance()
s1.deposit(6000)
s1.withdraw(4000)
s2 = BankAccount('Ahmed',20000)
s2.show_balance()
s2.deposit(8000)
s2.withdraw(20000)
