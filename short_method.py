import random
'''
1 for snake
-1 for water
0 for gun
'''

computer = random.choice([1, -1, 0])
player = input("Enter Your Input: ")
PlayerDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "🐍", -1: "💦", 0: "🔫"}

playerNum = PlayerDict[player]
print(f"You chose {reverseDict[playerNum]}")
print(f"The computer chose {reverseDict[computer]}")

if (computer == playerNum):
    print("Draw")
    
if (computer - playerNum == 1 or computer - playerNum == -2):
    print("You Won")
    
if (computer - playerNum == -1 or computer - playerNum == 2):
    print("You Lost")

 
# if computer == -1 and playerNum == 1 :
#     print("You Won")
# elif computer == -1 and playerNum == 0 :
#     print("You Lost")
# elif computer == -1 and playerNum == -1 :
#     print("Draw")
# elif computer == 1 and playerNum == 1 :
#     print("Draw")
# elif computer == 1 and playerNum == 0 :
#     print("You Won")
# elif computer == 1 and playerNum == -1 :
#     print("You Lost")
# elif computer == 0 and playerNum == 1 :
#     print("You Lost")
# elif computer == 0 and playerNum == 0 :
#     print("Draw")
# elif computer == 0 and playerNum == -1 :
#     print("You Won")
# else:
#     print("Invalid Input")

