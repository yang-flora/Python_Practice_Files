# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# #.format() function
# def tempConvert (celsius): 
#     fahrenheit = celsius*9/5 + 32 
#     return fahrenheit

# print("{:^5}{:^5}".format("C","F"))

# for c in range (-40, 41,10): 
#     fahr = tempConvert(c) 
#     print("{:>5.1f}{:>5.1f}".format(c, fahr))
    
    
# l1 = ["hello","bonjour","hola","nihao"]
# l2 = l1
# l2.append("ciao")
# print(l1)
# l3 = l1.copy()
# print(l3)


# #zodiac animal 01 by flora
# animals = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon",
# "Snake", "Horse", "Sheep", "Monkey", "Rooster",
# "Dog","Pig"]

# birthyear = eval(input("what is your birth year:"))
# remainder = (birthyear + 9) % 12
# Zodiacyear = animals[remainder-1]
# print("your Chinese zodiac animal is:", Zodiacyear)

#zodiac animal02 by prof
# animals = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon",
# "Snake", "Horse", "Sheep", "Monkey", "Rooster",
# "Dog","Pig"]

# birthyear = eval(input("what is your birth year:"))

# diff = birthyear-2020
# print("animal is:", animals[diff%12])


#ASCII
# print(ord ("a"))
# print(ord("9"))
# print(ord("!"))
# print(ord("π"))

# print(chr(90))
# print(chr(50))
# print(chr(128525))
# print(chr(30005),chr(33041), sep = "")


#Alphabet Problem by flora
# letter = input("please enter a letter:")
# alphabetP = ord(letter.upper())-64
# print("the position of that letter in the alphabet is", alphabetP)


#Alphabet Problem by prof
# def char_position(letter):
#     out = ord(letter)-64
#     return out

# x = input("enter a letter: ")
# x = x.upper()
# position = char_position(x)
# print(position)


#Caesar Cipher
# n= 3 #defining the ofset to shift
# plain_text = "hello".upper()
# cipher_text = ""

# for c in plain_text:
#     #find the position
#     c_unicode = ord(c)
#     c_index = ord(c) - ord("A")
    
#     #perform the shift
#     new_index = (c_index + n) % 26
    
#     #convert to new character
#     new_unicode = new_index + ord("A")
#     new_character = chr(new_unicode)
    
#     #append to the cipher text
#     cipher_text = cipher_text + new_character

# print("plain text is:", plain_text)
# print("cipher text is:", cipher_text)







