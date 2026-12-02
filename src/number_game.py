import random

def play_number_game():

    secret_number = random.randint(1, 10)
    attempts = 3

    print("Welcome to the Number Guessing Game!")
    print(f"You have {attempts} attempts to guess a number between 1 and 10.")

    while attempts > 0 :

        try:
            guess = int(input("Guess a number between 1 and 10: "))

        except ValueError:
            print("Invalid input! Please enter a valid integer.")
            continue

        if guess < 1 or guess > 10:
            print("Out of range! Please guess a number between 1 and 10.")
            continue
        
        if guess == secret_number:
            print("Congratulations! You guessed the correct number.")
            return

        elif guess < secret_number:
            print("Too low! Try again.")

        else:
            print("Too high! Try again.")

        attempts -= 1

    print(f"Game over!, you've run out of attempts. The correct number was {secret_number}.")