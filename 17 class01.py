# -*- coding: utf-8 -*-
"""
Created on Tue Mar 12 12:39:21 2024

@author: 15368
"""

# A = 0
# def increaseScore(): 
#     A = 0
#     A += 1
#     print("Value inside function", A)
# increaseScore()
# print("Value outside function", A)


# A = 0
# def increaseScore(): 
#     global A
#     A += 1
#     print("Value inside function", A)
# increaseScore()
# print("Value outside function", A)


# class Person: 
#     def __init__(self, name, age): 
#         self.name = name 
#         self.age = age
# p1 = Person("John", 36)
# print(p1.name)
# print(p1.age)



#Practice 1
# class Vehicles:
#     def __init__(self, make, model, year):
#         self.make = make
#         self.model = model
#         self.year = year
# v1 = Vehicles("BMW", "CX5", 2019)
# print(v1.make)
# print(v1.model)
# print(v1.year)


#Practice 2
# class Person:
#     def __init__(self, name, age): 
#         self.name = name 
#         self.age = age
        
#     def birthday(self):
#         self.age += 1
#         print("happy birthday " + self.name + " " + "Your age is: " + str(self.age))
    
# p1 = Person("John", 36)
# p1.birthday()
# print(p1.name)
# print(p1.age)

#Dice Example
# import random
# class MSDice: 
#     def __init__ (self, n): 
#         self.n = n 
#         self.value = 1
#     def getValue(self):
#         return self.value
#     def setValue(self, newValue):
#         if newValue < 1:
#             self.value = 1
#         else: 
#             self.value = newValue
#     def roll(self):
#         newValue = random.randint(1, self.n)
#         print(newValue)
#         self.setValue(newValue)

# d1 = MSDice(20)
# # for i in range(10):
# #     d1.roll()
    
# d1.value = 31
# print(d1.getValue())


#Cash register
# class cashRegister:
#     #initialize and empty listt to hold purchased items
#     def __init__(self):
#         self.__items = []
#         self.__prices = []
#     #reset the cash register
#     def reset(self):
#         self.__items = []
#         self.__prices = []
   
#     #methods to simulate adding items to the register
#     def scan_items(self, item, price):
#         self.__items.append(item)
#         self.__prices.append(price)
#         print("The item was added to the cash register.")
       
#     def total_items(self):
#         total = 0.0
#         print("The items in the cash reigister are: ")
#         for item in self.__items:
#             print(item)
#         for price in self.__prices:
#             total += price
#         print("The total is: ", total)

# c1 = cashRegister()

# c1.scan_items("milk", 5.45)
# c1.scan_items("egg", 2.69)
# c1.scan_items("soap", 3.89)

# c1.total_items()
    
