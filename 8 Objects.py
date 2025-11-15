# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

#Moving Ball Problem once

# import graphics
# win = graphics.GraphWin("Moving Ball",500,500)
# centre = graphics.Point(150,200)
# x_old = centre.getX()
# y_old = centre.getY()
# circ = graphics.Circle(centre,50)
# circ.setFill("purple")
# circ.draw(win)

# p = win.getMouse()
# x_new = p.getX()
# y_new = p.getY()
# circ.move(x_new - x_old, y_new - y_old)
# win.getMouse()
# win.close()

#string
superhero = "super" +"man"
print(superhero)
greet3 = "hello"*3
print(greet3)
L = len(greet3)
print(L)


#user name
firstname = str(input("input your first name please: "))
lastname = str(input("input your last name please: "))
username = firstname[0] + lastname[0:]
username1 = username.lower()
print("Your username is:", username1)


#List for loop
fruits = ["apple", "banana", "orange", "pineapple"]
for i in fruits:               
    print("Do you like to eat", i+"s?")

#archery target problem
import graphics
def main():
    colors = ["white","black", "blue", "red", "yellow"]
    circ = []
    win = graphics.GraphWin("archery target",300,300)
    centre = graphics.Point(150,150)
    rad = 100
    for i in range(0, 5, 1):
        cir = graphics.Circle(centre, rad)
        cir.setFill(colors[i])
        circ.append(cir)
        rad -= 20
        cir.draw(win)
    win.getMouse()
    win.close()

main()



