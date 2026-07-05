import random

# List of words
words = [
    "python",
    "computer",
    "keyboard",
    "programming",
    "developer"
]

# Select a random word
word = random.choice(words)


def play_game():
    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    print("=" * 40)
    print("        WELCOME TO HANGMAN")
    print("=" * 40)

    while True:

        # Display current progress
        display = ""
        completed = True

        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "
                completed = False

        print("\nWord :", display)
        print(f"Remaining Attempts : {max_attempts - incorrect_guesses}")
        print("Guessed Letters :", " ".join(sorted(guessed_letters)))

        if completed:
            print("\n🎉 Congratulations! You guessed the word:", word)
            break

        guess = input("\nEnter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single alphabet.")
            continue

        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            incorrect_guesses += 1
            print("❌ Wrong Guess!")

        if incorrect_guesses == max_attempts:
            print("\n💀 Game Over!")
            print("The correct word was:", word)
            break


while True:
    play_game()

    choice = input("\nDo you want to play again? (y/n): ").lower()

    if choice != "y":
        print("\nThank you for playing!")
        break

    word = random.choice(words)