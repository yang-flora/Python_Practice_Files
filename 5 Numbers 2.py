# -*- coding: utf-8 -*-
"""
Created on Tue Jan 30 14:59:32 2024

@author: 15368
"""

#100!
def fact(number):
    result = 1
    for i in range(1, number):
        result *= i
    return result

print(fact(100))


#ladder's length
import math
def main():
    print("this program is a program to determine the length of the ladder")
    height = float(input("The height of the house is:"))
    angle = float(input("The angle of the ladder is:"))
    angler = (math.pi/180) * angle
    length = height / math.cos(angler)
    print("this program is a program to determine the length of the ladder is",length)
    
#main()

#order graph

#import numpy as np
#import matplotlib.pyplot as plt

#t = np.arange(100)
print(t)
y = 2*t**2+4
print(y)
plt.plot(t,y)
plt.xlabel("Time")
plt.ylabel("y")
plt.title("second order graph")


#cosine wave
import numpy as np
import matplotlib.pyplot as plt
x = np.arange(-10,10,0.5)
print(x)
y = np.cos(x)
print(y)
plt.plot(x,y)
plt.xlabel("x")
plt.ylabel("cos")
plt.title("Cosine Wave")
