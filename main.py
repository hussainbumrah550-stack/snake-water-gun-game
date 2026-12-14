import random

print("WELCOME TO THE GAME : SNAKE , WATER , GUN")
print("SNAKE = 1 , WATER = 2 , GUN = 3")

computer = random.randint(1,3)

player = int(input("enter the number 1 to 3 :"))

print(f"computer chose {computer}")
print(f"player chose {player}")

if computer == player:
    print("match draw because value same ! better luck next tym")

if computer ==1 and player==2 :
    print("you lose ! better luck next tym")
if computer ==2 and player==1 :
    print("you win! congrulations")
if computer ==1 and player==3 :
    print("you win ! congrulation")
if computer ==3 and player==1 :
    print("you lose! better luck next tym")
if computer ==2 and player==3 :
    print("you lose ! better luck nxt tym")
if computer ==3 and player==2 :
    print("you win !congrulations")
    
# one or methad but this methad name is matrix is so different from this 

import random
 
print("WELCOME TO THE GAME : SNAKE,WATER,GUN")
print("SNAKE = 0, WATER = 1, GUN = 2")

result_matrix = [
    [0, 1, -1],
    [-1, 0, 1],
    [ 1, -1,0]
]

computer = random.randint(0,2)
player = int(input("ENTER THE NUMBER 0 to 2 : "))

print(f"computer choose {computer}")
print(f"player choose {player}")

result = result_matrix[player][computer]

if  result == 1:
    print("you win ! congrulation")
elif result == -1:
    print("you lose! better luck next tym")
else:
    print("draw hogaya")
    
