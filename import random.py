guessing_game.py
import random

def play_game(max_number):
    number_to_guess = random.randint(1, max_number)
    attempts = 7
    attempts_used = 0

    print(f"\nI'm thinking of a number between 1 and {max_number}.")

    while attempts_used < attempts:
        try:
            guess = int(input(f"Attempt {attempts_used + 1}/{attempts}: Enter your guess: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue  # does NOT count as an attempt

        attempts_used += 1

        if guess > number_to_guess:
            print("Too high!")
        elif guess < number_to_guess:
            print("Too low!")
        else:
            print(f"🎉 Congratulations! You guessed the number in {attempts_used} attempts.")
            return True  # player won

    # If loop ends, player lost
    print(f"\nGame Over! The correct number was {number_to_guess}.")
    return False


def main():
    max_number = 100  # starting difficulty

    while True:
        play_game(max_number)

        # Increase difficulty (bonus feature)
        max_number += 50

        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing! 👋")
            break


if __name__ == "__main__":
    main()