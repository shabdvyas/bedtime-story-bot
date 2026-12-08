#!/usr/bin/env python3
"""Bedtime Story Bot - a friendly storyteller that creates short bedtime stories."""
import random

STORIES = {
    "space": [
        "sailed past the twinkling stars in a silver rocket",
        "met a friendly moon-cat who knew every constellation by name",
        "found a lost comet and helped it find its way home",
    ],
    "jungle": [
        "followed a firefly deep into the whispering jungle",
        "helped a baby elephant find its favourite watering hole",
        "discovered a hidden treehouse full of singing birds",
    ],
    "magic": [
        "found a glowing key that opened a door to a floating castle",
        "met a kind wizard who taught a spell that makes stars giggle",
        "discovered a pocket-sized dragon who loved bedtime songs",
    ],
    "ocean": [
        "rode on the back of a gentle turtle across a coral reef",
        "found a treasure chest that only opened with a kind word",
        "helped a sleepy whale sing a lullaby to the whole ocean",
    ],
}
ENDINGS = [
    "And with a happy heart, {name} drifted off to sleep under the soft moonlight. The End.",
    "From that night on, {name} always remembered: kindness makes every adventure better. The End.",
    "And as the stars came out, {name} yawned, smiled, and fell fast asleep. The End.",
]

def tell_story(name, theme):
    theme = theme.lower().strip()
    if theme not in STORIES:
        print(f"Sorry, I don't know the '{theme}' theme yet. Try: {', '.join(STORIES)}")
        return
    events = random.sample(STORIES[theme], 2)
    print(f"\n--- A Bedtime Story for {name} ---")
    print(f"Once upon a time, {name} {events[0]}.")
    print(f"Then, {name} {events[1]}.")
    print(random.choice(ENDINGS).format(name=name))
    print("Good night! Sweet dreams!\n")

def main():
    print("=== Bedtime Story Bot ===")
    print("I tell short bedtime stories. Themes: space, jungle, magic, ocean")
    print("Type 'quit' at any prompt to say good night.\n")
    try:
        name = input("What is the hero's name? ").strip()
        if name.lower() in ("quit", "exit", "bye"):
            print("Good night!")
            return
        if not name:
            name = "Alex"
        while True:
            theme = input("Pick a theme (space/jungle/magic/ocean): ").strip().lower()
            if theme in ("quit", "exit", "bye"):
                print("Good night! Sweet dreams!")
                break
            tell_story(name, theme)
            again = input("Another story? (yes/no): ").strip().lower()
            if again not in ("yes", "y"):
                print("Good night! Sweet dreams!")
                break
    except (EOFError, KeyboardInterrupt):
        print("\nGood night!")

if __name__ == "__main__":
    main()
