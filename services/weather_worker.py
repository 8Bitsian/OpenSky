# Standard library imports
import requests

# Third-party imports
from PyQt6.QtCore import pyqtSignal, QThread

# Global Constants
BASE_URL = "https://api.openweathermap.org/data/2.5" # Add "weather" or "forecast"
GEOCODE_URL = "https://api.openweathermap.org/geo/1.0/direct"

class WeatherWorker(QThread):
    succeeded = pyqtSignal(dict, dict)
    failed = pyqtSignal(str)

    def __init__(self, city, api_key, units):
        super().__init__()
        self.city = city
        self.api_key = api_key
        self.units = units

    def run(self):
        try:
            geo_params = {
                "q": self.city,
                "limit": 5,
                "appid": self.api_key,
            }

            geocoder_response = requests.get(
                f"{GEOCODE_URL}", 
                params=geo_params, 
                timeout=10
            )
            geocoder_response.raise_for_status()

            matches = geocoder_response.json()
            if not matches:
                self.failed.emit(f"No location found for {self.city}.")
                return
            
            place = matches[0]
            lat = place["lat"]
            lon = place["lon"]

            params = {
                "lat": lat,
                "lon": lon,
                "appid": self.api_key,
                "units": self.units,
            }

            current_response = requests.get(
                f"{BASE_URL}/weather", 
                params=params, 
                timeout=10
                )
            current_response.raise_for_status()

            forecast_response = requests.get(
                f"{BASE_URL}/forecast", 
                params=params, 
                timeout=10
            )
            forecast_response.raise_for_status()

            self.succeeded.emit(
                current_response.json(),
                forecast_response.json(),
            )

        except requests.RequestException as error:
            self.failed.emit(str(error))
        except (KeyError, IndexError, TypeError):
            self.failed.emit("The location or weather response was unexpected.")