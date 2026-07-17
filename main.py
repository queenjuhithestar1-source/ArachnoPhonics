# ─────────────────────────────────────────────────────────────
# ArachnoPhonics — main game
# ─────────────────────────────────────────────────────────────

import random
import time
import spiderDraw as sd

from functions import (
    introduction,
    load_words,
    build_display,
    check_word,
    clear_screen
)


MAX_WRONG = 6


SPIDER_STAGES = [
    sd.spider_0,
    sd.spider_1,
    sd.spider_2,
    sd.spider_3,
    sd.spider_4,
    sd.spider_5,
    sd.spider_6,
]


def play_round():
    introduction(input("Your name: "))

    words = load_words("words.txt")

    word = random.choice(words).upper()

    correct = []
    incorrect = []
    tries = 0

    game = True

    while game:

        SPIDER_STAGES[tries]()

        progress = build_display(word, correct)
        print(progress)

        tries = check_word(correct, incorrect, word, tries)

        # Win check
        progress = build_display(word, correct)

        if "_" not in progress:
            print("You won!")
            game = False

        # Lose check
        elif tries >= MAX_WRONG:
            print("You lost!")
            print(f"The word was: {word}")
            game = False

        clear_screen()
        time.sleep(1)


def main():
    playing = True

    while playing:
        play_round()

        again = input("Play again? (y/n): ").lower()

        if again not in ("y", "yes"):
            playing = False

    print("Thanks for playing ArachnoPhonics!")


main()