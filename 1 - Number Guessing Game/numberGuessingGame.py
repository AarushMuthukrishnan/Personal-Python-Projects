import random
import time

print("Welcome to the Number Guessing Game!")
time.sleep(2)

#Game loop
while True:
    while True:
        #We can't put int here since if the user enters something other than int, an error will appear
        difficulty = input("Enter the level difficulty(1-10): ")
        try:
            int(difficulty)
            if not difficulty.isdigit() or not int(difficulty) in range(1,10):
                print("Please enter a number between 1 and 10!") 
            else:
                break
        except:
            print(f"Please enter an integer number!") 
    #Not actually processing. Just for fun
    print("Processing...")
    time.sleep(random.randint(3,5))
    numRange = 10**int(difficulty)
    print(f"The number will be between 1 and {numRange}.")
    triesLeft = 11 - int(difficulty)
    guesses = []
    while True:
        number = (random.randint(1,numRange))
        while True:
            guess = input("Guess the number:")
            try:
                int(guess)
                if not guess.isdigit() or not int(guess) in range(1,numRange+1):
                    print(f"Please enter a number between 1 and {numRange}!") 
                elif guess in guesses:
                    print("You already guessed that number!")
                else:
                    break
            except:
                print(f"Please enter an integer number!") 
        if int(guess) == number:
            print("Correct!")
            break
        else:
            triesLeft -= 1
            if(triesLeft == 0):
                print(f"Incorrect! No more tries left! The correct number was {number}")
                break
            else:
                print(f"Incorrect! {triesLeft} tries left!")
                guesses.append(guess)
    if input("Press enter to play again or any other key to quit") != "":
        break
