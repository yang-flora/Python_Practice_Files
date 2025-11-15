# -*- coding: utf-8 -*-
"""
Created on Thu Mar 14 12:38:35 2024

@author: 15368
"""

# #Cash register
# class cashRegister:
#     def __str__(self):
#         return "class to model cash register"
#     def __init__(self):
#         self._items = []
#         self._prices = []
#     def reset(self):
#         self._items = []
#         self._prices = []
        
#     def scan(self, retail_item, get_price):
#         self._items.append(retail_item)
#         self._prices.append(get_price)
#         print("The item was added to the cash register.")
        
#     def total_prices(self):
#         total = 0.0
#         print("The items in the cash reigister are: ")
#         print()
#         for item in self._items:
#             print(item)
#             print()
#         for price in self._prices:
#             total += price
#         print("The total is: ")
#         print()
#         print(total)

# c1 = cashRegister()

# # c1.scan("milk", 5.45)
# # c1.scan("egg", 2.69)
# # c1.scan("soap", 3.89)

# # item, price = input("scan your item by entering name and price(separated by space), type 'no' to finish: ").split()
# # while item: #need to be corrected
# #     c1.scan(item, price)
# #     item, price = input("scan your item by entering name and price(separated by space), type 'no' to finish: ").split()

# # c1.total_prices()

# print(c1)


#Bank Account
class bankAccount():
    def __str__(self):
        return "class to model bank account that can deposit, withdraw, and transfer money"
    def __init__(self):
        self.setBalance(0.0)
    def getBalance(self):
        return self.__balance
    def setBalance(self, newBalance):
        if newBalance < 0:
            raise ValueError("Invalid Balance")
        self.__balance = newBalance
        
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        
    def withdraw(self, amount):
        if amount > self.__balance: 
            raise ValueError("You don't have sufficient fund for withdrawal")
        self.__balance -= amount
    
    def transfer(self, amount, toAccount):
        if self.__balance > amount:
            toAccount.setBalance(toAccount.getBalance()+amount)
            self.__balance -= amount
        else:
            raise ValueError("You don't have sufficient fund for withdrawal")

checking = bankAccount()  
saving = bankAccount()
checking.deposit(500)
checking.withdraw(200)
checking.transfer(200,saving)
print(checking.getBalance())
print(saving.getBalance())
# checking.withdraw(400)




