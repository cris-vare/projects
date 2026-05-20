import random

def roll():
    dice = random.randint(1,6)
    return dice

while True:
    
    toggle = input("press 'y/n' to play ").lower()
    if toggle != 'y' and toggle != 'n':
        print("Not valid char")
    elif toggle == 'y':
        print(f"({roll()}, {roll()})")
    else:
        break

print("you are out")

# making rolling dice. wow. so cool. fuck this proj
