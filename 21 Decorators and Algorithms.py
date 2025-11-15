# -*- coding: utf-8 -*-
"""
Created on Tue Mar 26 12:39:08 2024

@author: 15368
"""

# def decorator(func): 
#     def wrapper(): 
#         #[code to extend the behaviour of func()] 
#         func() 
#     return wrapper

#Simple Decorator Example 1
# def bilingual(func):
#     def wrapper(): 
#         print("Bonjour!") 
#         func() 
#     return wrapper

# @bilingual  #Using decorators: @decorator
# def greeting():
#     print("hello!")
    
# greeting()


#Simple Decorator Example 2
# def twice(func):
#     def wrapper():
#         func()
#         func()
#     return wrapper

# @twice
# @bilingual
#=greetIng = twice(bilingual(greeting))


# def greeting():
#     print("Attention!")
    
# greeting()

#Simple Decorator Example 3
# import math
# def twice(func): 
#     def wrapper(*args,**kwargs): 
#         func(*args,**kwargs) 
#         func(*args,**kwargs) 
#     return wrapper

# @twice

#the following part is to be corrected
# def greeting(name, msg):
#     print("hello!")

# print(greeting,name, 3, "hello", end = "", sep = ",")


#Timer Example
# import time
# def timer(func): 
#     def wrapper(*args, **kwargs): 
#         tic = time.perf_counter() 
#         value = func(*args, **kwargs) 
#         toc = time.perf_counter() 
#         elapsed_time = toc - tic 
#         print(f"Elapsed time: {elapsed_time:0.4f} seconds") 
#         return value 
#     return wrapper


# l = [10, 13, 25, 42, 50, 28, 72, 63]
# print(l.index(50))


#Linear Search Algorithm
# def linearSearch(mylist, value):
#     for i in range(len(mylist)):
#         if mylist[i] == value:
#             return i
#     return -1

# l = [10, 13, 25, 42, 50, 28, 72, 63]

# print(linearSearch(l, 25))

# #Binary Search Algorithm
# def binarySearch(l,x): 
#     low = 0 
#     high = len(l)-1 
#     while low<= high: 
#         mid = (low+high)//2 
#         item = l[mid] 
#         if x == item: 
#             return mid 
#         elif x< item: 
#             high = mid-1 
#         else: 
#             low = mid+1 
#     return -1


import functools

def decorator(func):
    @functool.wraps(func)
    def wrapper_decorators(*args, **kwargs):
        #do something before
        value = func(*args, **kwargs) 
        #do something after
        return value 
    return wrapper_decorator
