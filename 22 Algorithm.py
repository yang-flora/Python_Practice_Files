# -*- coding: utf-8 -*-
"""
Created on Thu Mar 28 12:38:07 2024

@author: 15368
"""

# import time
# def timer(func):
#     def wrapper(*args, **kwargs): 
#             tic = time.perf_counter() 
#             value = func(*args, **kwargs) 
#             toc = time.perf_counter() 
#             elapsed_time = toc - tic 
#             print(f"Elapsed time: {elapsed_time:0.4f} seconds") 
#             return value 
#     return wrapper 

# @timer 
# def myFunc():
#     for i in range(1000000):
#         i+=1

# myFunc()


# def fact(n): 
#     if n ==0: 
#         return 1 
#     else: 
#         return n*fact(n-1)
# print(fact(5))


# def fib(n):
#     if n == 0:
#         return 0
#     elif n == 1 or n == 2:
#         return 1
#     else:
#         return fib(n-1) + fib(n-2)

# print(fib(6))
 

# def oldfib(n):
#     if n == 0:
#         return 0
#     elif n<3:
#         return 1
#     else:
#         a_n2 = 0
#         a_n1 = 1
#         for i in range(n-1):
#             a_n = a_n1 + a_n2
#             a_n2, a_n1 = a_n1, a_n
#     return a_n

# print(oldfib(40))


def mergeSort(l): 
    if len(l)>1: 
        #divide the list in half 
        mid = len(l)//2 
        list1 = l[:mid] 
        list2 = l[mid:] 
        list1=mergeSort(list1) 
        list2=mergeSort(list2) 
        
        l = merge(list1,list2) 
    return l 
            
