import random

print("WELCOME TO THE GUESSING GAME")

number = random.randint(1, 10)

guess = int(input("Guess a number between 1 and 10: "))

if guess == number:
    print("Congratulations! You guessed correctly.")
else:
    print("Wrong guess!")
    print("The correct number was:", number)

print("THANK YOU FOR PLAYING")