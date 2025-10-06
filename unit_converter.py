# unit_converter.py
def unit_converter():
    print("unit converter (meters to cm, km, inches, feet!)")
    meters = float(input("enter length in meters:"))
    print(f"{meters} m = {meters*100} cm")
    print(f"{meters} m = {meters/1000} km")
    print(f"{meters} m = {meters*39.37:.2f} inches")
    print(f"{meters} m = {meters*3.281:.2f} feet")
    # Run it
    unit_converter()
    
