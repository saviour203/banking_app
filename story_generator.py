# story_generator.py
import random
def story_generator():
    characters = ["a wizard", "a knight", "a dragon", "a princess"]
    places = [" in a castle", "in the forest", "on a mountain", "by the sea"]
    actions = ["found a treasure", "fought a monster", "cast a spell", "saved the kingdom"]
    story = f"One day, {random.choice(characters)} {random.choice(places)} {random.choice(actions)}."
    print(story)
    # Run it
    story_generator()
    