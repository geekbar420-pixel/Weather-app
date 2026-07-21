import requests

API_KEY = "c5781d3bff62ec9860863d4e932daf67" #replace with actual API key
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "imperial"}
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        print(f"City: {data['name']}, Temp: {temp}°F, Condition: {desc}")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    city = input("Enter city name:")
    get_weather(city)
