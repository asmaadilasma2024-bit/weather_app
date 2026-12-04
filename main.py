import os
import requests

from dotenv import load_dotenv

from api.weather import WeatherClient
from utils.helpers import WeatherData, format_weather


def main():

    # Load environment variables
    load_dotenv()

    api_key = os.getenv("WEATHER_API_KEY", "").strip()

    city = os.getenv("WEATHER_CITY", "Cairo").strip()

    if not api_key:
        print("Error: API key not found in .env file.")
        return

    try:

        # Create WeatherClient object
        client = WeatherClient(api_key)

        # Get weather data from the API
        data = client.get_weather(city)

        # Organize the retrieved data using our custom class
        weather = WeatherData(data)

        # Display formatted results
        print(format_weather(weather))

    except requests.exceptions.Timeout:

        print("Timeout: The request took too long.")

    except requests.exceptions.ConnectionError:

        print("Connection failed. Check your internet connection.")

    except requests.exceptions.HTTPError as error:

        status_code = error.response.status_code

        if status_code == 401:
            print("Error 401: Invalid or inactive API key.")

        elif status_code == 404:
            print("Error 404: City not found.")

        elif status_code == 429:
            print("Error 429: API request limit exceeded.")

        else:
            print(f"HTTP Error: {status_code}")

    except requests.exceptions.RequestException as error:

        print(f"Request error: {error}")

    except ValueError as error:

        print(f"Data error: {error}")


if __name__ == "__main__":
    main()