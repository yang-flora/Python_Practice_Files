# -*- coding: utf-8 -*-
"""
Created on Fri Nov 18 08:25:52 2022

@author: nikna
"""
import random
class PlayingCard:
  def __init__(self,rank,suit):
    self.rank = rank
    self.suit = suit

  def getRank(self):
    return self.rank

  def getSuit(self):
    return self.suit

  def value(self):
    if self.rank>10:
      return 10
    else:
      return self.rank
  def convertSuit(self):
       suitDictHex = {"h":"b","d":"c","c":"d","s":"a"}
       return suitDictHex[self.suit]
  def convertRank(self):
       if self.rank <12:
           hexRank ='{0:x}'.format(self.rank)
       else: #deal with problem of extra knight card in unicode
           hexRank = '{0:x}'.format(self.rank+1)
       return hexRank
  def __str__(self):
       hexValue = "1f0"+self.convertSuit()+self.convertRank()
       decValue = int(hexValue,16)
       return chr(decValue)



# crd = PlayingCard(11,"s")
# print(crd)
# print(crd.value())

# print(chr(int("A5", 16)))
# print(chr(int("1F0A1",16)))



class Deck:
 def __init__(self):
   self.cardDeck = []
   for r in range(1,14):
     for s in ["h","c","s","d"]:
       self.cardDeck.append(PlayingCard(r,s))
   
 
 def dealCard(self):
   card = self.cardDeck.pop(0)
   return card

 def cardsLeft(self):
   return len(self.cardDeck)

 def printDeck(self):
       for c in self.cardDeck:
           print(c,end=" ")
 def shuffle(self):
   random.shuffle(self.cardDeck)
 def dealCard(self):
   card = self.cardDeck.pop(0)
 def sortbySuit(self):
   self.cardDeck.sort(key=PlayingCard.getSuit)
 def sortbyRank(self):
   self.cardDeck.sort(key=PlayingCard.getRank)

         

crd = Deck()
crd.printDeck()
print("========================================")
crd.shuffle()
crd.printDeck()
print("========================================")
print(crd.dealCard())
crd.printDeck()
print("========================================")
crd.sortbyRank()
crd.printDeck()
print("========================================")
crd.sortbySuit()
crd.printDeck()
print("========================================")
