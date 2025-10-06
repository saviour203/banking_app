# countdown_timer.py
import time
def countdown_timer():
    seconds = int(input("Enter number of seconds."))
    while seconds > 0:
        print("Time left:", seconds, "seconds")
        time.sleep(1)
        seconds -= 1
        print("Time's up!")
        # Run it
        countdown_timer()

