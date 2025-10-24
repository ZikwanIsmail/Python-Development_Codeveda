import requests

# Function to fetch and display weather data
def get_weather(city, api_key):
    """
    Fetches weather data for a given city using OpenWeatherMap API.
    Displays the data in a user-friendly format.
    Handles errors like network issues, invalid responses, or API errors.
    """
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        city_name = data.get('name', 'Unknown')
        country = data.get('sys', {}).get('country', 'Unknown')
        temp = data.get('main', {}).get('temp', 'N/A')
        humidity = data.get('main', {}).get('humidity', 'N/A')
        weather_desc = data.get('weather', [{}])[0].get('description', 'N/A')
        wind_speed = data.get('wind', {}).get('speed', 'N/A')

        print(f"\nWeather in {city_name}, {country}:")
        print(f"- Temperature: {temp}°C")
        print(f"- Humidity: {humidity}%")
        print(f"- Description: {weather_desc.capitalize()}")
        print(f"- Wind Speed: {wind_speed} m/s")

    except requests.exceptions.HTTPError as e:
        if response.status_code == 401:
            print("Error: Invalid API key. Please check your OpenWeatherMap API key.")
        elif response.status_code == 404:
            print("Error: City not found. Please check the city name.")
        else:
            print(f"HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to the API. Check your internet connection.")
    except requests.exceptions.Timeout:
        print("Error: Request timed out. Try again later.")
    except requests.exceptions.RequestException as e:
        print(f"Request Error: {e}")
    except ValueError:
        print("Error: Unable to parse the response as JSON. The API might be down or returning invalid data.")

# Main function to run the script
if __name__ == "__main__":
    api_key = "a9e58b44859dfbe0fc40d7714cf8006c"  # your actual key

    if not api_key:
        print("API key is missing! Please enter your OpenWeatherMap API key.")
        exit(1)

    city = input("Enter the city name (e.g., London): ").strip()
    if not city:
        print("City name cannot be empty.")
    else:
        get_weather(city, api_key)
