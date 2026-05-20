import random
import os

def referee(user, bot):
    print(f"user:{user} bot:{bot}")
    if user == "r" and bot == "s":
        print("user wins")
    elif user == "p" and bot == "r":
        print("user wins")
    elif user == "s" and bot == "p":
        print("user wins")
    elif user == bot:
        print("tie")
    else:
        print("bot wins")

key = ["r", "p", "s"]

while True:
    user = input("Pick anything from s/r/p: ")
    if user not in key:
        print("not any choices")
        continue
    bot =  random.choice(key)
    
    referee(user, bot)

    should_continue = input("continue the game? y/n: ")
    if should_continue == 'n':
        break
    else:
        os.system("cls")
        continue

print("thanks for playing")
    

