
import random

number = random.randint(1, 50)
attempts = 5

print("Guess the number between 1 and 50")

for i in range(attempts):
    guess = int(input("Enter your guess: "))

    if guess == number:
        print("Congratulations! You guessed correctly.")
        break
    elif guess < number:
        print("Too Low! Try a higher number.")
    else:
        print("Too High! Try a lower number.")

else:
    print("Game Over!")
    print("The correct number was:", number)
    