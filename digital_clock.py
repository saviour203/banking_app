# digital_clock.py
def digital_clock():
    print("digital_clock (press ctrl + c to stop)")
    try:
        while True:
            current_time = time.strftime("%H:%M:%S")
            print(current_time, end="\r")
            time.sleep(1)
    except keyboardinterrupt:
print("\nclock stopped")
# Run it
digital_clock()


   


