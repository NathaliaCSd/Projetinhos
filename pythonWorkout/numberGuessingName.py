import random

number = random.randint(1,100)

name = input("Enter your name: ")
print(f"Hello, {name}! Can U guess the number I'am thinking? ")
guess = False
chances = 0

while guess == False and chances < 3:
    user_guess = int(input("Enter your guess "))
    chances += 1
    
    if user_guess == number:
        print(f"Congrats! U guessed the number! ")
        guess = True
    elif user_guess < number:
        print("Your guess is too low!")
    else:
        print("Your guess is too high!")
        
    if chances == 3:
        print(f"Oh no, {name}! U used all your chances. The secret number was {number}. Try again next time!")
    