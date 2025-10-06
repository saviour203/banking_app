# weather_app.py
def weather_app():
    city = input("enter your city")
    # dummy response (no internet needed)
    weather_data = {"lagos":"sunny, 32c","abuja":"partly cloudly,28c","london":"rainy, 18c","new york":"cloudy, 22c"}
    print("weather:", weather_data.get(city.lower(), "weather data not available."))
    # Run it
    weather_app()
    