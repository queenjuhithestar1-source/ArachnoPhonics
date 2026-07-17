# ─────────────────────────────────────────────────────────────
# ArachnoPhonics — helper functions
# ─────────────────────────────────────────────────────────────

import time


def introduction(name):
    print(f"""
==================================
Welcome to ArachnoPhonics, {name}!
==================================
""")


def load_words(path):
    """Return a list of words read from path."""
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


def build_display(secret, guessed_letters):
    """Return the word with unguessed letters replaced by '_'."""
    return " ".join(c if c in guessed_letters else "_" for c in secret)


def check_word(correct, incorrect, word, tries):
    guess = input("Guess a letter: ").lower()

    if guess in correct or guess in incorrect:
        print("You already guessed that.")

    elif guess in word.lower():
        correct.append(guess)

    elif guess.isalpha() and len(guess) == 1:
        incorrect.append(guess)
        tries += 1

    else:
        print("Please enter a single letter.")

    return tries


def clear_screen():
    print("\n" * 50)