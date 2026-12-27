import unittest

from weather_app import format_weather, get_weather


class WeatherAppTests(unittest.TestCase):
    def setUp(self) -> None:
        self.payload = {
            "name": "London",
            "sys": {"country": "GB"},
            "main": {
                "temp": 18.2,
                "feels_like": 17.6,
                "humidity": 72,
            },
            "wind": {"speed": 4.3},
            "weather": [{"description": "partly cloudy"}],
        }

    def test_format_weather(self) -> None:
        result = format_weather(self.payload)
        self.assertIn("London, GB", result)
        self.assertIn("Temperature: 18.2 C", result)
        self.assertIn("Humidity: 72%", result)
        self.assertIn("Partly Cloudy", result)

    def test_empty_city_validation(self) -> None:
        with self.assertRaises(ValueError):
            get_weather("", "test-key")

    def test_missing_api_key_validation(self) -> None:
        with self.assertRaises(ValueError):
            get_weather("London", "")

    def test_invalid_payload_validation(self) -> None:
        with self.assertRaises(ValueError):
            format_weather({})


if __name__ == "__main__":
    unittest.main()
