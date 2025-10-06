# bmi_calculator.py
def bml_calculator():
    print("BML Calculator (type 'exit' at any time to quit)")
    while True:
        weight_input = input("Enter your weight in kg")
        if weight_input.lower() == "exit":
            print("Goodbye")
            break
        height_input = input("Enter your height in meters:")
        if height_input.lower() == "exit":
            print("Goodbye")
            break
        # Validate input
        try:
            weigth = float(weight_input)
            heigth = float(height_input)
            if weigth <= 0 or heigth <= 0:
                print("Weight and height must be positive numbers.")
                continue
        except ValueError:
            print("Please enter valid numbered.")
            continue
        # Calculate BML
        bml = weigth / (heigth **2)
        print("Your BML is: {round(bml, 2)}")
        # ineterpret BML
        if bml < 18.5:
            print("Category: Underweight")
        elif 18.5 <= bml < 24.9:
            print("Category: Normal weight")
        elif 25 <= bml < 29.9:
            print("Category: Overweight")
        else:
            print("Category: Obese")
            # Run it
            bml_calculator()
            


            


       
   
    
