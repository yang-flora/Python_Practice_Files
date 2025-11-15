# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# import graphics

# win = graphics.GraphWin("My window",200,200)
# rect = graphics.Rectangle(graphics.Point(20,50),
# graphics.Point(180,199))
# rect.setFill("orange")
# rect.draw(win)


# #japan flag 1
# import graphics
# def japan_flag(flag_length):
#     flag_height = 2/3 * flag_length
    
#     win = graphics.GraphWin("Japanese flag", flag_length, flag_height)
    
#     win.setBackground("white")
    
#     flag_center = graphics.Point(flag_length/2, flag_height/2)
#     circle_radius = 100
    
#     circ = graphics.Circle(flag_center,circle_radius)
    
#     circ.setFill("red")
#     circ.setOutline("red")
    
#     circ.draw(win)
    
#     #wait for a mouse click
#     win.getMouse( )
#     #close the window
#     win.close ()

# japan_flag(600)


# # #japan flag 2
# import graphics

# width = 300
# margin = 2
# height = width *2 // 3
# win = graphics.GraphWin("flag", width +(2*margin), height+(2*margin))

# topLeft = graphics.Point(margin, margin)
# bottomrRight = graphics.Point(width + margin, height + margin)

# rect = graphics.Rectangle(topLeft, bottomrRight)

# rect.draw(win)

# centre = graphics.Point((width + margin)//2,(height + margin)//2)
# circ = graphics.Circle(centre, height//4)
# circ.setFill("dark red")
# circ.draw(win)

# #wait for a mouse click
# win.getMouse( )
# #close the window
# win.close ()

# #france flag

# import graphics

# width = 300
# margin = 2
# height = width *2 // 3
# win = graphics.GraphWin("flag", width +(2*margin), height+(2*margin))

# #france flag
# topLeftBlue = graphics.Point(margin, margin)
# bottomrRightBlue = graphics.Point(width//3, height + margin)

# topLeftRed = graphics.Point((width*2//3)+margin, margin)
# bottomrRightRed = graphics.Point(width+margin, height + margin)

# rectBlue = graphics.Rectangle(topLeftBlue, bottomrRightBlue)
# rectBlue.setFill("dark blue")
# rectBlue.setOutline("dark blue")
# rectBlue.draw(win)

# rectRed = graphics.Rectangle(topLeftRed, bottomrRightRed)
# rectRed.setFill("dark red")
# rectRed.setOutline("dark red")
# rectRed.draw(win)


# #wait for a mouse click
# win.getMouse( )
# #close the window
# win.close ()


# #Archery Target Problem

# import graphics

# def main():
#     win = graphics.GraphWin("Archery Target",300,300)
#     center = graphics.Point(150,150)
    
#     w = graphics.Circle(center, 100)
#     w.setFill("white")
#     w.draw(win)
    
#     bl = graphics.Circle(center, 80)
#     bl.setFill("black")
#     bl.draw(win)
    
#     b = graphics.Circle(center, 60)
#     b.setFill("blue")
#     b.draw(win)
    
#     r = graphics.Circle(center, 40)
#     r.setFill("red")
#     r.draw(win)
    
#     y = graphics.Circle(center, 20)
#     y.setFill("yellow")
#     y.draw(win)
    
#     #wait for a mouse click
#     win.getMouse( )
#     #close the window
#     win.close ()

# main()
    

# #drwa a triangle
# import graphics
# #win = graphics.GraphWin ("Click Me!",250, 250)
# #for i in range (5): 
# #    p = win.getMouse ( ) 
# #    print (" You clicked at:", p.getX(), p.getY())
# #win.close()

# win = graphics.GraphWin()
# print("draw a triangle by clicking on 3 points on the graphics window")
# point1 = win.getMouse()
# point2 = win.getMouse()
# point3 = win.getMouse()
# triangle = graphics.Polygon(point1, point2, point3)
# triangle.setFill("blue")
# triangle.draw(win)

# win.getMouse()
# win.close()