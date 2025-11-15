# -*- coding: utf-8 -*-
"""
Created on Thu Mar  7 12:43:43 2024

@author: 15368
"""

#Badminton Scores
# scoreA = 22
# scoreB = 15
# differ = scoreA - scoreB
# if (scoreA >= 21 or scoreB >= 21) and abs(scoreA - scoreB) > 1:
#     print("game over")
# else:
#     print("game continues")



#Badminton Simulations
# import random
# random.seed(0)

# #play a rally in the game    
# def playRally(A, B, server):
#     if server == "A":
#         prob = 0.4
#     else:
#         prob = 0.6
#     if random.random() < prob:
#         #playA wins the rally
#         A+=1
#         server = "A"
#     else:
#         #playB wins the rally
#         B+=1
#         server = "B"
#     return A, B, server
# #play one set of the game
# def playGame():
#     scoreA = 0
#     scoreB = 0
#     server = "A"
    
#     while not ((scoreA >= 21 or scoreB >= 21) and abs(scoreA - scoreB) > 1):
#         scoreA, scoreB, server = playRally(scoreA, scoreB, server)
#     return scoreA, scoreB


# Awins = 0
# Bwins = 0

# for i in range(1000):
#     scoreA, scoreB = playGame()
#     if scoreA < scoreB:
#         Bwins+=1
#     else:
#         Awins+=1

# print(Awins, Bwins)


#Brownian Motion
# import graphics
# import random
# import math
# import time 

# win = graphics.GraphWin ("Brownian",500,500)
# p1 = graphics.Point(250,250)
# particle = graphics.Circle(p1,10)
# particle.setFill("yellow")
# particle.draw(win)

# while win.checkMouse() == None:
#     time.sleep(0.1)
#     angle = random.random() * 2 * math.pi
#     p1 = particle.getCenter()
#     particle.move(math.sin(angle)*20, math.cos(angle)*20)
#     p2 = particle.getCenter()
#     line = graphics.Line(p1, p2).draw(win)

# win.getMouse()
# win.close()






