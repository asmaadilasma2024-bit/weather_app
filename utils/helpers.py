class WeatherData:

    def __init__(self, data):

        try:
            self.city = data["name"]

            self.country = data.get("sys", {}).get(
                "country", "Unknown"
            )

            self.temperature = float(
                data["main"]["temp"]
            )

            self.feels_like = float(
                data["main"]["feels_like"]
            )

            self.humidity = int(
                data["main"]["humidity"]
            )

            self.description = data["weather"][0][
                "description"
            ].capitalize()

        except (KeyError, IndexError, TypeError, ValueError) as error:

            raise ValueError(
                "The weather API returned an unexpected data format."
            ) from error


def format_weather(weather):

    return (
        f"\nWeather Report: {weather.city}, {weather.country}\n"
        f"Temperature: {weather.temperature:.1f} °C\n"
        f"Feels Like: {weather.feels_like:.1f} °C\n"
        f"Humidity: {weather.humidity}%\n"
        f"Conditions: {weather.description}\n"
    )