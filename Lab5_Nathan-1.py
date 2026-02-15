"""
Nathan Brooks
2/11/2026
Dice Rolling Terms
Rolls 2 dice and tells you the term of them
"""
import random

loopcheck = "y"
while loopcheck != "n":
    #Creates the rolls and lists them out
    firstValue = random.randint(1,6)
    secondValue = random.randint(1,6)
    print(f'{firstValue} {secondValue}')    

    total = firstValue + secondValue
    print(total)
    # Checks to see if the rolls are one of the terms and prints it out
    if total == 2:
        print("Snake Eyes!")
    elif total == 3:
        print("Ace Caught a Deuce!")
    elif total == 4 and firstValue == 2:
        print("Little Joe from Kokomo!")
    elif total == 5:
        print("Little Pheobe!")
    elif total == 6 and firstValue == 3:
        print("Jimmy Hicks from the Sticks!")
    elif total == 7 and (firstValue == 1 or firstValue == 6):
        print("Six Ace!")
    elif total == 8 and firstValue == 4:
        print("Eighter from Decatur!")
    elif total == 9:
        print("Nina from Pasadena!")
    elif total == 10 and firstValue == 5:
        print("Puppy Paws!")
    elif total == 11:
        print("Six Five no Jive!")
    elif total == 12:
        print("Boxcars!")
    else:
        print("No term for that roll!")
    loopcheck = input("Would you like to continue? Press 'y' for yes, or 'n' for no. \n")