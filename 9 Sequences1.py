# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# numberlist = []
# for i in range(1,11):
#     numberlist.append(i)
# print(numberlist)


##Octagon Problem
# from graphics import *

# def main():
#     points=[]
   
#     win = GraphWin("Octogon",300,300)
#     for i in range(8):
#         points.append(win.getMouse())
   
#     octagon = Polygon(points)
#     octagon.setFill("blue")
#     octagon.draw(win)
#     win.getMouse()
#     win.close()
# main()


# fruits = ["apple", "banana", "orange"]
# fruits.append("pineapple")
# fruits.insert(2,"cherry")
# fruits.remove("apple")
# print(fruits)


# s = "a photo of the day"
# s = s.lstrip()
# s = s.replace(" ","")
# print(s)

# #String Method Practice 2
# s1 = "It was the best of times, it was the worst of times, it was the age of wisdom, it was the age of foolishness, it was the epoch of belief, it was the epoch of incredulity, it was the season of Light, it was the season of Darkness, it was the spring of hope, it was the winter of despair, we had everything before us, we had nothing before us, we were all going direct to Heaven, we were all going direct the other way – in short, the period was so far like the present period, that some of its noisiest authorities insisted on its being received, for good or for evil, in the superlative degree of comparison only."

# print(s1.count("the"))
# print(s1.split())



#Pig Latin
# def engtopig(english):
#     piglatin = english[1:]+english[0]+"ay"
#     return piglatin

# def main():
#     sentence = input("Enter a sentence you want to convert to pig latin:")
#     sentence = sentence.split()
    
#     for i in range(len(sentence)):
#         piglatin = engtopig(sentence[i])
#         sentence[i] = piglatin
    
#     sentence = " ".join(sentence)
#     print(sentence)
# main()


#Acronym1
# def cvtacronym(words):
#     acronym = words[0]
#     return acronym
# def main():
#     sentence = input("Enter a sentence you want to convert to acronym:")
#     sentence = sentence.split()
#     for i in range(len(sentence)):
#         acronym = cvtacronym(sentence[i])
#         sentence[i] =acronym.upper()
#     sentence = "".join(sentence)
#     print(sentence)
# main()

#Acronym2
# def acronym(word):
#     return word[0].upper()

# def main():
#     sentence = input("Enter a sentence you want to convert to acronym:")
#     sentence = sentence.split()
    
#     for i in range(len(sentence)): 
#         output = acronym(sentence[i]) 
#         sentence[i] =output
    
#     sentence = "".join(sentence)
#     print(sentence)
# main()



# #Word Counts
# sentence = input("please enter a sentence to calculate the numbers:")
# sentence = sentence.split()

# print("the number of words is:", len(sentence))

# sum = 0
# for word in sentence:
#     sum = sum + len(word)

# avg = sum/len(sentence)
# print("the average word length in a sentence is:",avg)


#format
# import math
# print("The value of pi is {0:0.2}".format(math.pi))
# print("The value of pi is {0:0.5}".format(math.pi))
# print("You have ${0:0.2}".format(5.2))
# print("You have ${0:0.2f}".format(5.2))

# print("The value of pi is {0:10.5} and the value of e is {1:10.5}".format(math.pi, math.e))
# print("The value of pi is {0:0.5} and the value of e is {1:0.5}".format(math.pi, math.e))
# print("The value of pi is {1:0.5} and the value of e is {0:0.5}".format(math.pi, math.e))

# print("left justification:{0:<10}".format("Hi!"))
# print("right justification:{0:>10}".format("Hi!"))
# print("centre justification:{0:^10}".format("Hi!"))

# print("I will eat {1} and {0} for breakfast.".format ("eggs", "toast"))
# print("Hello {1}".format ("World","Universe","Galaxy")
# print("{0:0.2f} {1:0.2f}".format(2.3, 2.3468))