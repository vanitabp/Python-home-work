import random

def roll_dice():
    return random.randint(1,6)


result = 0

while result != 6:
    result = roll_dice()
    print("Dice roll:", result)

print("Got 6! Game over")