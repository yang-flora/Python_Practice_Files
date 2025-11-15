# -*- coding: utf-8 -*-
"""
Created on Tue Jan 30 14:51:03 2024

@author: 15368
"""

#Numpy Ecample 2： Coffee shop
import numpy as np
import matplotlib.pyplot as plt

x = np.arange(1,101)
print(x)

CostJava = 10.5*x+20
print(CostJava)

plt.plot(x,CostJava)
plt.xlabel("coffee weight in pound")
plt.ylabel("cost")
plt.title("Coffee shop")

CostPython = 8.5*x+150
print(CostPython)
plt.plot(x,CostPython)

plt.legend(["Java", "Python"])

#draw a red circle
import graphics

win = graphics.GraphWin()
centre = graphics.Point(100,100)
circ = graphics.Circle(centre, 30)
circ.setFill("red")
circ.draw(win)
win.getMouse()
win.close()