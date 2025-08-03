'''
   author:Gideon Wang
   date:4/08/2025
   version:1
   description:list functions to use
'''
#---------libraries------------
import random
from random import shuffle
from random import choice
#---------functions------------


#---------main program------------
sports=['football','rugby','hockey','basketball','cricket','volleyball']
sports.append("tennis")
print(sports)
shuffle(sports)#shuffle the order a list
print(sports)

rand_sport=choice(sports)#pick random from list
print(rand_sport)