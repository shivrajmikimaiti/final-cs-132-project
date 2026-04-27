import random

def get_guess():
    guess = int(input("Enter your guess (1-100): "))
    return guess

def play_game():
    secret = random.randit(1,100)
    print("I have picked a number between 1 to 100, try and guess it!")
    while True:
        guess = get_guess()
        if guess == secret:
            print("Correct! Congratulations you got it.")
            break

        
play_game()