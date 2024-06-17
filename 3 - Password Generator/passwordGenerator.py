import time
import random

print("Welcome to Password Generator!")
# Doesn't actually load, just for fun!
print("Loading...")
time.sleep(random.randint(2,5))

print("Our system will generate a secure password for you based on your preferences!")
time.sleep(2)
print("First off, do you want the password easy to remember?")
while True:
    remember = input("Enter 'y' or 'n'")
    if remember.lower() == 'y':
        remember = True
    elif remember.lower() == 'n':
        remember = False
    else:
        print("Please enter 'y' or 'n'")