# typing_speed_test.py
import time
def typing_speed_test():
    text = "python makes coding fun and powerful."
    print("type this sentence as fast as you can.")
    print("\n{text}\n")
    input("press enter when ready...")
    start = time.time()
    typed = input("\nnow type here:")
    end = time.time()
    speed = len(typed.split()) / (end - start)*60
    print(f"/n time taken:{round(end - start, 2)} seconds")
    print(f"speed: {round(speed, 2)} words per minute")
    if typed == text:
        print("perfect typing!")
    else:
        print("some mistakes were made.")
        # Run it
        typing_speed_test()