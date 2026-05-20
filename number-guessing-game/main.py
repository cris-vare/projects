# guessing game that tells user if they are too high or low. guess the num
import random

num = random.randint(1,100)

while True:

    try:
        userinput = int(input("Guess what the mystery num is: "))
        if userinput > num:
            print("number too high")
        elif userinput < num:
            print("number too low")
        else:
            print("Correct")
            break

    except ValueError:
        print("Not a num")
        
    
        