
# PROJECT 02: NUMBER GUESSING GAME & WORD COUNTER

import random
import string
from collections import Counter


# Game settings
MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 10
STARTING_SCORE = 100
POINTS_LOST = 10


# Number guessing game
def play_game(best_score):

    print("\n========== NUMBER GUESSING GAME ==========")
    print(f"Guess a number between {MIN_NUMBER} and {MAX_NUMBER}.")
    print(f"You have {MAX_ATTEMPTS} attempts.")
    print(f"Starting score: {STARTING_SCORE}")

    # Generate the secret number only once per game
    secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)

    attempts = 0
    score = STARTING_SCORE
    won = False

    while attempts < MAX_ATTEMPTS:

        try:
            guess = int(input("\nEnter your guess: "))

            if guess < MIN_NUMBER or guess > MAX_NUMBER:
                print("Please enter a number between 1 and 100.")
                continue

        except ValueError:
            print("Invalid input! Please enter a whole number.")
            continue

        attempts += 1

        if guess == secret_number:
            print("Congratulations! Your guess is correct.")
            won = True
            break

        elif guess < secret_number:
            print("Too low! Try a higher number.")

        else:
            print("Too high! Try a lower number.")

        score = max(0, score - POINTS_LOST)
        print("Attempts used:", attempts)
        print("Current score:", score)

    if won:
        print("\nYou won the game!")
    else:
        score = 0
        print("\nGame over! You have used all your attempts.")
        print("The correct number was:", secret_number)

    print("Total attempts used:", attempts)
    print("Final score:", score)

    if won and score > best_score:
        best_score = score
        print("New best score!")

    print("Best score:", best_score)

    return best_score


# Word counter tool
def count_words(filename):

    print("\n========== WORD COUNTER ==========")

    try:
        # Open and read the text file safely
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", filename)
        print("Please check the file name and try again.")
        return

    except UnicodeDecodeError:
        print("Unable to read the file. Please use a UTF-8 text file.")
        return

    # Remove punctuation
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    # Split text into individual words
    words = text.split()

    # Count word frequencies
    word_counts = Counter(words)

    total_words = sum(word_counts.values())
    unique_words = len(word_counts)

    print("\nTotal words:", total_words)
    print("Unique words:", unique_words)

    if total_words == 0:
        print("The file is empty or contains no words.")
        return

    print("\nTop 10 Most Common Words")
    print("-" * 25)
    print(f"{'Word':<15}{'Count':>8}")
    print("-" * 25)

    for word, count in word_counts.most_common(10):
        print(f"{word:<15}{count:>8}")

    print("-" * 25)


# Main menu
def main():

    best_score = 0

    while True:

        print("\n===================================")
        print("       PROJECT 02 MAIN MENU")
        print("===================================")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a Text File")
        print("3. Quit")
        print("===================================")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":

            best_score = play_game(best_score)

        elif choice == "2":

            filename = input(
                "Enter the text file name (default: sample.txt): "
            ).strip()

            if filename == "":
                filename = "sample.txt"

            count_words(filename)

        elif choice == "3":

            print("\nThank you for using Project 02!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")


# Start the program
if __name__ == "__main__":
    main()
