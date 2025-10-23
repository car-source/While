import random

print("=== Code Along 2: Guessing Game ===")

secret = random.randint(1, 20)
attempts = 0
guess = None

while guess != secret:
    attempts += 1

    if attempts > 3:
        print("Sorry you failed to guess the number in less than 3 attempts.")
        break

    guess = int(input("Guess a number between 1 and 20: "))

    if guess < secret:
        print("Your guess is too low. Try again.")
        continue

    if guess > secret:
        print("Your guess is too high. Try again.")
        continue

    if guess == secret:
        print(f"You guessed it in {attempts} attempts.")
        break

print("Game Over")
