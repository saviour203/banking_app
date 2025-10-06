# dice_roller.py
import random
def dice_roller():
    while True:
        input("Press Enter to roll the dice...")
        dice = random.randint(1,6)
        print("You rolled a {dice}")
        again = input("Roll again? (y/n): ").lower()
        if again != "y":
            print("Thanks for playing!")
            break
        # Run it
        dice_roller()
        