# -*- coding: utf-8 -*-
"""
Created on Wed Mar 20 16:10:25 2024

@author: 15368
"""


#Inheritance
# class Person():
#     def __init__(self, name, age):
#         self.name = name
#         self.age =age
        
#     def printC1(self):
#         print("hello", self.name)

# class Student(Person):
#     pass
# class Teacher(Person):
#     pass

# s1 = Student("flora", 11)
# t1 = Teacher("Ethan", 16)
        
# print(s1.name)
# print(t1.name)
        

# class Student(Person):
#     def __init__(self, name, age, GPA):
#         Person.__init__(self, name, age)
#         self.GPA = GPA
# s1 = Student("flora", 11, 4.0)

# print(s1.name)
# print(s1.GPA)

# class Teacher(Person):
#     def __init__(self, name, age, subject):
#         Person.__init__(self, name, age)
#         self.subject = subject
#     def printC1(self):
#         print("hello", self.name, "you teach", self.subject)
        
# t1 = Teacher("Snape", 50, "Potions") 

# print(t1.name)
# print(t1.subject)
# t1.printC1()


# class Student(Person):
#     def __init__(self, name, age, year):
#         Person.__init__(self, name, age)
#         self.graduationyear = year
        
#     def welcome(self):
#         print("Welcome", self.name, "to the class of", self.graduationyear)

# s1 = Student("Harry", 16, 2020)
# print(s1.graduationyear)
# s1.welcome()
        




#GIFS

# import random
# import math
# from PIL import Image, ImageDraw

# p1 = [250, 250] #starting point of particle
# p2 = [0,0]      #next point to travel to
# pointList=[]
# images=[]
# #create Image
# im = Image.new('RGB', (500, 500), (200, 200, 200))
# #create draw object
# draw = ImageDraw.Draw(im)
# #draw particle on the background
# draw.ellipse((p1[0] - 10, p1[1] - 10, p1[0] + 10, p1[1] + 10), fill=(255, 255, 20),outline=(0, 0, 0))

# images.append(im)


# im = Image.new('RGB', (500, 500), (200, 200, 200))
# draw = ImageDraw.Draw(im)
  
# angle = random.random()*2*math.pi
# #define new centre
# p2[0]= p1[0]+math.cos(angle)*20
# p2[1]= p1[1]+math.sin(angle)*20
# pointList.append(p2.copy())
  
# #draw ellipse in new position
# draw.ellipse((p2[0] - 10, p2[1] - 10, p2[0] + 10, p2[1] + 10), fill=(255, 255, 20),outline=(0, 0, 0))

# for i in range(len(pointList)-1):
#        draw.line((pointList[i][0], pointList[i][1], pointList[i+1][0], pointList[i+1][1]), fill=(255, 255, 0), width=2)
#        p1 = p2.copy()

# images[0].save('pillow_imagedraw2.gif', save_all=True, append_images=images[1:], optimize=False, duration=40, loop=0)



# #Badminton Simulation
# class Player():
#     def __init__(self, prob):
#         self.score = 0
#         self.prob = prob
        

