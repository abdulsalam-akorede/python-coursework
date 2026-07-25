# Author: Abdulsalam Akorede
# Purpose: Create a word guessing game similar to Wordle
# Creativity: I added a limit of five guesses. If the user does not guess the word
# within five attempts, the game ends with a "Game Over" message and then restarts.
secret = "mosiah"

play_again = "yes"

while play_again == "yes":
    guess = ""
    guess_count = 0
    max_guesses = 5

    print("Welcome to the word guessing game!")
    print("Your hint is:", "_ " * len(secret))

    while guess != secret and guess_count < max_guesses:
        guess = input("What is your guess? ").lower()
        guess_count = guess_count + 1

        if len(guess) != len(secret):
            print("Sorry, the guess must have the same number of letters as the secret word.")
        else:
            hint = ""
            for i in range(len(secret)):
                if guess[i] == secret[i]:
                    hint = hint + guess[i].upper() + " "
                elif guess[i] in secret:
                    hint = hint + guess[i] + " "
                else:
                    hint = hint + "_ "
            print("Your hint is:", hint)

    if guess == secret:
        print("Congratulations! You guessed it!")
        print(f"It took you {guess_count} guesses.")
    else:
        print("Game Over! You used all five guesses.")
        print(f"The secret word was: {secret}")

    play_again = input("Do you want to play again? (yes/no): ").lower()
