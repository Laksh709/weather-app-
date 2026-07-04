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
            
        else:
            print(f"Error... Could  not find the {city_name},please check your spelling")
   
    except requests.exceptions.RequestException:
        print("❌ Error: Could not connect to the weather service network.")

def weatherapp(latitude, longitude,api_key1):
    


if __name__== "__main__":
    My_Api_Key = "1846ab8f04ea26b09a52714ae732af5e"
    print("--- Welcome to coordinates finder app ---")
    user_city = input("Enter a city name: ")
    
    if My_Api_Key == "Insert your api key":
        print("🚨 Configuration Error: Please insert your OpenWeatherMap API key in the script!")
    else:
        locator(user_city, My_Api_Key)    
 