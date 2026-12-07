import random

WORDS = ["python", "banana", "guitar", "planet", "window"]
MAX_WRONG = 6


def play():
    word = random.choice(WORDS)
    guessed = []          # letters the player has tried
    wrong = 0

    print("=== HANGMAN ===")
    print(f"You can make {MAX_WRONG} wrong guesses.\n")

    while wrong < MAX_WRONG:
        # Build the display, e.g. "p _ t h _ n"
        display = ""
        for letter in word:
            display += letter + " " if letter in guessed else "_ "
        print("Word:", display.strip())
        print("Guessed:", " ".join(guessed) if guessed else "-")
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")

        if "_" not in display:
            print(f"\nYou won! The word was '{word}'.")
            return

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
        elif guess in guessed:
            print("You already guessed that.\n")
        elif guess in word:
            guessed.append(guess)
            print("Correct!\n")
        else:
            guessed.append(guess)
            wrong += 1
            print("Wrong!\n")

    print(f"Game over! The word was '{word}'.")


if __name__ == "__main__":
    play()
