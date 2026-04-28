import random

def get_guess():
    guess = int(input("Enter your guess (1-100): "))
    return guess

def give_feedback(guess, secret):
    if guess < secret:
        print("Too low! Guess higher.\n")
    elif guess > secret:
        print("Too high! Guess lower.\n")
    else:
        print("Correct! Congratulations!")

def play_game():
    secret = random.randint(1, 100)
    attempts = 0
    print("\nI have picked a number between 1 and 100. Try to guess it!\n")
    while True:
        guess = get_guess()
        attempts += 1
        give_feedback(guess, secret)
        if guess == secret:
            print(f"You guessed it in {attempts} attempt(s).")
            break

play_game()