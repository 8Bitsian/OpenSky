# Standard library imports
from PyQt6.QtGui import QGuiApplication
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone

# Third-party imports
from PyQt6.QtWidgets import ( 
    QApplication,
    QMessageBox,
    QDialog
)

# Local-library imports
from ui.managers.theme_manager import ThemeManager
from services.weather_worker import WeatherWorker
from ui.dialogs.settings_window import SettingsWindow
from ui.widgets.images import (
    weather_icon_filename,
    get_icon_path,
    reload_svg_widgets,
    reload_button_icons,
)

class MainController:
    def __init__(self, window, settings, widgets):
        self.window = window
        self.settings = settings

        self.city_title = widgets["city_title"]
        self.main_temp = widgets["main_temp"]
        self.main_desc = widgets["main_desc"]
        self.current_image = widgets["current_image"]
        self.forecast_tiles = widgets["forecast_tiles"]
        self.theme_button = widgets["theme_button"]
        self.settings_button = widgets["settings_button"]

        self.unit_mode = settings.value("units", "metric")
        if self.unit_mode not in ("metric", "imperial", "standard"):
            self.unit_mode = "metric"

        self.theme_mode = settings.value("theme", "light")
        if self.theme_mode not in ("light", "dark"):
            self.theme_mode = "light"

        self.worker = None

    def center_on_screen(window):
        """Center the main window and setttings dialog on the primary screen."""
        screen = window.screen() or QGuiApplication.primaryScreen()
        if screen is None:
            return

        available = screen.availableGeometry()
        frame = window.frameGeometry()
        frame.moveCenter(available.center())
        window.move(frame.topLeft())

    def fetch_weather(self):
        """Get the current most weather data for the forecast."""
        api_key = str(self.settings.value("api_key", "") or "").strip()
        city_name = str(self.settings.value("city", "") or "").strip()

        if not api_key:
            QMessageBox.warning(
                self.window, "Missing API Key",
                "Enter a valid OpenWeatherMap.org API key in Settings.",
            )
            return

        if not city_name:
            QMessageBox.warning(
                self.window, "Missing Location",
                "Enter a valid city name in Settings.",
            )
            return

        self.city_title.setText("Loading weather...")

        self.worker = WeatherWorker(city_name, api_key, self.unit_mode)
        self.worker.succeeded.connect(self.show_weather)
        self.worker.failed.connect(self.show_error)
        self.worker.start()

    def open_settings(self):
        """Open the settings dialog window."""
        dialog = SettingsWindow(self.settings, self.window)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.unit_mode = self.settings.value("units", "metric")
            self.fetch_weather()

    def temperature_unit(self):
        """Return the appropriate unit depending on the preferred temperature unit."""
        return {
            "metric": "°C",
            "imperial": "°F",
            "standard": "°K"
        }.get(self.unit_mode, "°C")

    def show_weather(self, current, forecast):
        """Acts as a dispatcher for showing the current most weather data."""
        self.show_current_weather(current)
        self.show_five_day_forecast(forecast)
    
    def show_current_weather(self, current):
        """Get weather data for the current day forecast."""
        condition = current["weather"][0]["description"]
        now = datetime.now(timezone.utc).timestamp()
        is_day = current["sys"]["sunrise"] <= now < current["sys"]["sunset"]

        filename = weather_icon_filename(condition, is_day)
        icon_path = get_icon_path(filename, self.theme_mode)
        self.current_image.load(str(icon_path))
        self.current_image.setProperty("iconFileName", filename)

        unit = self.temperature_unit()    
        temp = current["main"]["temp"]
        feels_like = current["main"]["feels_like"]
        
        self.city_title.setText(current["name"])
        self.main_temp.setText(f"{temp:.1f}{unit}")
        self.main_desc.setText( f"{condition.capitalize()}\nFeels like {feels_like:.1f}{unit}")

    def show_five_day_forecast(self, forecast):
        """Get weather data for the five day forecast."""
        unit = self.temperature_unit()
        
        # Forecast timestamps are UTC - shift to city's local time zone prior to grouping by date
        city_offset = timedelta(seconds=forecast["city"]["timezone"])
        days = defaultdict(lambda: {"temps": [], "icons": []})

        for item in forecast["list"]:
            utc_time = datetime.strptime(
                item["dt_txt"], "%Y-%m-%d %H:%M:%S"
            ).replace(tzinfo=timezone.utc)

            local_date = (utc_time + city_offset).date()
            condition = item["weather"][0]["description"].capitalize()
            is_day = item["sys"]["pod"] == "d"

            days[local_date]["temps"].append(item["main"]["temp"])
            days[local_date]["icons"].append((condition, is_day))

        forecast_days = sorted(days.items())[:5]
        for index in range(5):
            tile = self.forecast_tiles[index]
            if index >= len(forecast_days):
                tile["container"].setVisible(False)
                tile["forecast_date"].clear()
                tile["forecast_high"].clear()
                tile["forecast_low"].clear()
                continue
                
            date, day = forecast_days[index]
            high = max(day["temps"])
            low = min(day["temps"])
            forecast_condition, forecast_is_day = Counter(day["icons"]).most_common(1)[0][0]

            filename = weather_icon_filename(forecast_condition, forecast_is_day)
            icon_path = get_icon_path(filename, self.theme_mode)
            tile["forecast_icon"].load(str(icon_path))
            tile["forecast_icon"].setProperty("iconFileName", filename)
            
            tile["forecast_date"].setText(date.strftime("%a %d"))
            tile["forecast_high"].setText(f"H: {high:.1f}{unit}")
            tile["forecast_low"].setText(f"L: {low:.1f}{unit}")
            tile["container"].setVisible(True)

    def show_error(self, message):
        """Show error message if application cannot connect to OpenWeatherMap.org API."""
        self.city_title.setText("Could not load weather.")
        QMessageBox.critical(self.window, "Weather Request Failed", message)

    def switch_theme(self):
        """Switch the application theme if theme button is pressed."""
        next_theme = "dark" if self.theme_mode == "light" else "light"

        if ThemeManager.theme_manager(
            QApplication.instance(), next_theme, self.window
        ):
            self.theme_mode = next_theme
            self.settings.setValue("theme", next_theme)

            reload_svg_widgets(self.window, next_theme)
            reload_button_icons(
                (self.theme_button, self.settings_button),
                next_theme
            )