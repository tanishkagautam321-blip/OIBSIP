import requests
from requests.exceptions import RequestException
city=input("Enter city name : ")
print("Searching Weather for",city)
params={"name":city}
url="https://geocoding-api.open-meteo.com/v1/search"
try:
    response=requests.get(url,params=params)
    response.raise_for_status()
    data=response.json()
except RequestException:
    print("Unable to connect to Geocoding API. Check your internet connection.")
    exit()
if "results" not in data or not data["results"]:
    print("City not found")
    exit()
location=data["results"][0]
latitude=location["latitude"]
longitude=location["longitude"]
weather_url="https://api.open-meteo.com/v1/forecast"
weather_params={"latitude":latitude,"longitude":longitude,"current":"temperature_2m,relative_humidity_2m,wind_speed_10m"}
try:
    weather_response=requests.get(weather_url,params=weather_params)
    weather_response.raise_for_status()
    weather_data=weather_response.json()
except RequestException:
    print("Unable to fetch weather data. Please try again.")
    exit()
current_weather=weather_data["current"]
temperature=current_weather["temperature_2m"]
humidity=current_weather["relative_humidity_2m"]
wind_speed=current_weather["wind_speed_10m"]
print("Temperature",temperature,"°C")
print("Humidity",humidity,"%")
print("wind_speed:",wind_speed,"km/h")
