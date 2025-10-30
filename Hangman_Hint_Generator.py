# SMART HANGMAN HINT GENERATOR
# ----------------------------------
# Developed for AI Lab Mini Project
# Author: (Your Name)
# ----------------------------------

import random
import nltk
from nltk.corpus import wordnet as wn

# Download WordNet data (only once)
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)

# Word list for the Hangman game
word_list = ["apple", "python", "elephant", "school", "computer", "river", "planet"]

# Function to generate smart hints using WordNet
def generate_hint(word):
    synsets = wn.synsets(word)
    if synsets:
        definition = synsets[0].definition()
        examples = synsets[0].examples()
        hint = f"Hint: {definition}"
        if examples:
            hint += f" Example: {examples[0]}"
    else:
        hint = "Hint: Think of something common!"
    return hint

# Main game function
def play_hangman():
    word = random.choice(word_list)
    guessed = ["_"] * len(word)
    attempts = 6
    used_letters = set()

    print("\n🎮 Welcome to Smart Hangman!")
    print("You have 6 chances. Let's begin!\n")

    while attempts > 0 and "_" in guessed:
        print("Word: ", " ".join(guessed))
        print(f"Attempts left: {attempts}")
        print(f"Used letters: {', '.join(sorted(used_letters))}\n")

        guess = input("Enter a letter (or type 'hint' for a clue): ").lower()

        if guess == "hint":
            print(generate_hint(word))
            print()
            continue

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter!\n")
            continue

        if guess in used_letters:
            print("You already used that letter!\n")
            continue

        used_letters.add(guess)

        if guess in word:
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
            print("✅ Good guess!\n")
        else:
            attempts -= 1
            print("❌ Wrong guess!\n")

    if "_" not in guessed:
        print(f"🎉 Congrats! You guessed the word: {word}")
    else:
        print(f"😢 Game Over! The word was: {word}")

# Run the game
if __name__ == "__main__":
    play_hangman()
