import random

secret_number = random.randint(1, 30)
attempts = 0
max_attempts = 5
print("Let's play a Number guessing Game!")
print("I am thinking of a number between 1 and 30.")
print(f"you have {max_attempts} attempts to guess it.\n")

while attempts < max_attempts:

    try:
        guess = int(input(f"Attempt {attempts + 1} Enter your guess: "))
        attempts += 1

        if guess == secret_number:
            print(f"Correct! The number was {secret_number}.")
            break
        elif guess < secret_number:
            print('Too low! Try again\n')
        else:
            print("Too high! Try again\n.")

    except ValueError:
        print("Please enter a valid number.\n")


if attempts == max_attempts and guess != secret_number:
    print(f"you are out of attempts. The number was {secret_number}")