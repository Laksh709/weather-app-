import requests


def weatherapp ( city_name , api_key):
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    query_parameters = {
        "q": city_name,
        "appid": api_key,
        "units": "metric" 
    }
    emoji_mapping = {
    "01d": "☀️",  # Clear sky (day)
    "01n": "🌙",  # Clear sky (night)
    "02d": "🌤️",  # Few clouds (day)
    "02n": "☁️",  # Few clouds (night)
    "03d": "☁️",  # Scattered clouds
    "04d": "☁️",  # Broken clouds
    "09d": "🌧️",  # Shower rain
    "10d": "🌦️",  # Rain
    "11d": "⛈️",  # Thunderstorm
    "13d": "❄️",  # Snow
    "50d": "🌫️"   # Mist
}

    try:
        response = requests.get(base_url, params=query_parameters)
        weatherdata= response.json()

        if response.status_code == 200:
            current_temperature= weatherdata["main"]["temp"]
            description = weatherdata["weather"][0]["description"]
            humidity = weatherdata["main"]["humidity"]
            icon_code = weatherdata["weather"][0]["icon"]
            weather_emoji = emoji_mapping.get(icon_code, "☁️")

            print(f"\n {weather_emoji} The weather in the city {city_name.title()} is given below")
            print(f" Temperature = {current_temperature}°C")
            print(f"Condition = {description}")
            print(f"Humidity = {humidity}")

        else:
            print(f"Error... Could not find the {city_name},please check your spelling")
    except requests.exceptions.RequestException:
        print("❌ Error: Could not connect to the weather service network.")

if __name__== "__main__":
    My_Api_Key = "1846ab8f04ea26b09a52714ae732af5e"
    print("--- Welcome to the Weather App ---")
    user_city = input("Enter a city name: ")
    
    if My_Api_Key == "Insert your api key":
        print("🚨 Configuration Error: Please insert your OpenWeatherMap API key in the script!")
    else:
        weatherapp(user_city, My_Api_Key)    
