# 1- import the random module
import random

# 2 - get data
from data import actions, places_or_things, subjects

# start the headline generation loop

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {places_or_thing}"

    print("\n" + headline)
    user_input = input("Do you want another headline? (yes / no)".strip().lower())

    if user_input != "yes":
        break

# final message
print("Thanks for using the Fake News Headline Generator")
