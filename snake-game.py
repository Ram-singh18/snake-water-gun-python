# snake water game 
import random

# 1 for snake, -1 for water, 0 for gun
computer = random.choice([-1, 0, 1])
youdict = {"snake": 1, "water": -1, "gun": 0}
reversedict = {1: "snake", -1: "water", 0: "gun"}

youstr = input("Enter your choice (snake, water, gun): ").lower()
if youstr not in youdict:
    print("Invalid input! Please enter 'snake', 'water', or 'gun'.")
    exit()

you = youdict[youstr]

print(f"You chose {reversedict[you]}\nComputer chose {reversedict[computer]}")

if computer == you:
    print("draw")
else:
    if computer == -1 and you == 1:
        print("you win")
    elif computer == -1 and you == 0:
        print("you lose")
    elif computer == 1 and you == -1:
        print("you lose")
    elif computer == 1 and you == 0:
        print("you win")
    elif computer == 0 and you == -1:
        print("you win")
    elif computer == 0 and you == 1:
        print("you lose")
    else:
        print("something wrong")
