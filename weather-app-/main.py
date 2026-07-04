import requests


def locator ( city_name , api_key):
    base_url = "http://api.openweathermap.org/geo/1.0/direct"
    query_parameters ={
      "q": city_name,
      "appid": api_key,
      
} 
        
    try:
        
        response = requests.get(base_url, params=query_parameters)
        loactiondata= response.json()

        if response.status_code == 200:
            latitude= loactiondata[0]["lat"]
            longitude = loactiondata[0]["lon"]

            print(f"Latitude = {latitude}")
            print(f"Longitude = {longitude}")
            return latitude , longitude

            
        else:
            print(f"Error... Could  not find the {city_name},please check your spelling")
   
    except requests.exceptions.RequestException:
        print("❌ Error: Could not connect to the weather service network.")

def weatherapp(latitude, longitude,api_key1):
    base_url1= "https://api.openweathermap.org/data/2.5/weather"
    query_parameters1={
 "lat": latitude,
 "lon": longitude,
  "appid":api_key1,
 "units":"metric", 
      
} 
    try:
        response1 = requests.get(base_url1, params=query_parameters1)
        weatherupdate= response1.json()

        if  response1.status_code== 200:
             tempertaure = weatherupdate["main"]["temp"]
             feelslike = weatherupdate["main"]["feels_like"]
             humidity = weatherupdate["main"]["humidity"]  

             print(f"The temperature is {tempertaure} celcius but feels like{feelslike} celsius")  
             print(F"The humidity is {humidity}")   

        else:
             print("Please enters the details carefully")
    except requests.exceptions.RequestException:  
         print("Probles in connectimg to the server")      
             


if __name__== "__main__":
    My_Api_Key = "1846ab8f04ea26b09a52714ae732af5e"
    print("--- Welcome to coordinates finder app ---")
    user_city = input("Enter a city name: ")
    
    if My_Api_Key == "Insert your api key":
        print(
            "🚨 Configuration Error: Please insert your OpenWeatherMap API key!"
        )
    else:
        # 1. Get the coordinates from the locator function
        lat, lon = locator(user_city, My_Api_Key)

        # 2. Pass those coordinates straight into the weatherapp function
        if lat and lon:
            weatherapp(lat, lon, My_Api_Key)