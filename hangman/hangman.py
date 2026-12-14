# 1. Create 'hangman.py'.                                                                           DONE *
# 2. Download the provided English word list or define a secret word array.                         DONE *
# 3. Use random.choice() to select a word.                                                          DONE *
# 4. Track correctly guessed letters in a set and display a masked string (e.g. '_ A _ H E O N').   DONE *
# 5. Limit mistakes to 6 and display corresponding ASCII stage art for each incorrect guess.        DONE *

import random
from pathlib import Path

STAGES = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """,
]

MAX_MISTAKES = 6


def load_words(filepath: Path) -> list[str]:
    """Load non-empty alphabetic words from the word list file."""
    with filepath.open("r", encoding="utf-8") as f:
        return [
            line.strip().upper()
            for line in f
            if line.strip().isalpha()
        ]


def get_masked_word(word: str, correct_guesses: set[str]) -> str:
    """Return the word with unguessed letters masked as underscores."""
    return " ".join(letter if letter in correct_guesses else "_" for letter in word)


def play_hangman() -> None:
    """Run an interactive game of Hangman."""
    words_path = Path(__file__).parent / "words.txt"
    words = load_words(words_path)
    secret_word = random.choice(words)

    correct_guesses: set[str] = set()
    wrong_guesses: set[str] = set()
    mistakes = 0

    print("Welcome to Hangman!")

    while mistakes < MAX_MISTAKES:
        print(STAGES[mistakes])
        masked = get_masked_word(secret_word, correct_guesses)
        print(f"Word: {masked}")
        if wrong_guesses:
            print(f"Wrong guesses ({mistakes}/{MAX_MISTAKES}): {', '.join(sorted(wrong_guesses))}")

        if all(letter in correct_guesses for letter in secret_word):
            print(f"\nCongratulations! You guessed the word: {secret_word}")
            return

        guess = input("\nGuess a letter: ").strip().upper()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabetic letter.")
            continue

        if guess in correct_guesses or guess in wrong_guesses:
            print(f"You already guessed '{guess}'. Try another letter.")
            continue

        if guess in secret_word:
            correct_guesses.add(guess)
        else:
            wrong_guesses.add(guess)
            mistakes += 1

    print(STAGES[mistakes])
    print(f"Game over! You ran out of guesses. The word was: {secret_word}")


if __name__ == "__main__":
    play_hangman()
