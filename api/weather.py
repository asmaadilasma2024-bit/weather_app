import requests


class APIClient:

    def __init__(self, base_url, key):
        self.base_url = base_url
        self.key = key

    def get(self, params):

        safe_params = dict(params)
        safe_params["appid"] = self.key

        response = requests.get(
            self.base_url,
            params=safe_params,
            timeout=10
        )

        response.raise_for_status()

        return response.json()


class WeatherClient(APIClient):

    def __init__(self, key):

        super().__init__(
            "https://api.openweathermap.org/data/2.5/weather",
            key
        )

    def get_weather(self, city):

        params = {
            "q": city,
            "units": "metric"
        }

        return self.get(params)