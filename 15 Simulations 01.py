# -*- coding: utf-8 -*-
"""
Created on Tue Mar  5 12:49:24 2024

@author: 15368
"""

#Scanning Documents by flora
# amount = 0
# page = input("Do you want to scan this page? Yes/No ") 
# while page != "No": 
#     amount += 1 
#     print("subtotal is:", 5 * amount)
#     page = input("Do you want to scan this page? Yes/No ") 
# print("total price is: ", 5 * amount)
        

#Scanning Documents by prof
# def cost(p):
#     subtotal = 5*p
#     return subtotal

# word = input("Do you want to scan this page? Yes/No ") 
# p = 0

# while word != "No": 
#     p += 1 
#     subtotal = cost(p)
#     print("subtotal is: ", subtotal)
#     word = input("Do you want to scan this page? Yes/No ")
# print("Total is : ", subtotal)

#Prime Numbers
# import math
# while True: 
#     n = int(input("Enter a number n>2: ")) 
#     if n >2: 
#         break
#     else: 
#         print("The number must be greater than 2, Please try again")
        
# divideTest = 2
# prime = True

# while divideTest <= math.sqrt(n):
#     if n % divideTest == 0:
#         prime = False
#         break
#     divideTest += 1
    
# print(prime)


# import random
# # random.seed(0)
# print(random.randrange(0,102,2))

#Coin Toss Problem
# import random
# random.seed(0) #same output
# samples = [random.randint(1,2) for i in range(1000)]
# heads = samples.count(1)
# tails = samples.count(2)

# print("Heads#", heads, "Tails# ", tails)

#Video Game Problem by flora
# import random
# rates = random.random()
# if rates < 0.7144:
#     print("Common")
# elif rates < 0.9439:
#     print("Rare")
# elif rates < 0.9896:
#     print("Epic")
# else:
#     print("lengdary")
    
#Video Game Problem by prof
# import random

# def VideoGame():
#     num = random.random()
#     if num < 0.71:
#         return"common"
#     elif num < 0.93:
#         return"rare"    
#     elif num < 0.988:
#         return"epic" 
#     else:
#         return"lengdary"
        
# print(VideoGame())

#Video Game Problem by prof 2
# import random

# things = ["common", "rare", "epic", "lengdary"]
# chance = [71.44, 22.79, 4.57, 1.20]

# results = random.choices(things, chance, k=1000)

# from collections import Counter
# print(Counter(results))
