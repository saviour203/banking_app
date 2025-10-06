# temp_converter.py
def temp_converter():
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    choice = input("Choose (1 or 2): ")
    if choice == "1":
        c = float(input("Enter a temperature in Celsius."))
        f = (c * 9/5) + 32
        print("Temperature in Fahrenheit.", f)
    elif choice == "2":
        f = float(input("Enter a temperature in Fahrenheit:"))
        c = (f - 32) * 5/9
        print("Temperature in Celsius:", c)
    else:
        print("invalid choice")
        
