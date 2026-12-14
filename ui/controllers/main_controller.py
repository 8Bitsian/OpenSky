# Standard library imports
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Local-library imports
from ui.widgets.images import (
    get_icon_path,
    load_icon,
    weather_icon_filename
)
from ui.dialogs.settings_window import SettingsWindow
from services.weather_worker import WeatherWorker

# Third-party imports
from PyQt6.QtWidgets import ( 
    QApplication,
    QListWidgetItem,
    QMessageBox,
)

def apply_theme(self, theme_name):
    theme_path = Path(__file__).parent / "themes" / f"{theme_name}.qss"

    try:
        stylesheet = theme_path.read_text(encoding="utf-8")
    except OSError as error:
        QMessageBox.warning(self, "Theme Error", f"Could not load theme:\n{error}")
        return

    QApplication.instance().setStyleSheet(stylesheet)
    self.theme_mode = theme_name
    self.settings.setValue("theme", theme_name)

def switch_theme(self):
    next_theme = "dark" if self.theme_mode == "light" else "light"
    self.apply_theme(next_theme)

def open_settings(self):
    dialog = SettingsWindow(self.settings, self)
    if dialog.exec():
        self.unit_mode = self.settings.value("units", "metric")

def set_units(self, units):
    self.unit_mode = units
    self.fetch_weather()

def fetch_weather(self):
    api_key = self.settings.value("api_key", "").strip()
    city_name = self.settings.value("city", "").strip()

    if not api_key:
        QMessageBox.warning(
            self, "Missing API Key",
            "Enter a valid OpenWeatherMap.org API key.",
        )
        return

    if not city_name:
        QMessageBox.warning(
            self, "Missing Location",
            "Enter a valid city name.",
        )
        return

    self.fetch_button.setEnabled(False)
    self.current_label.setText("Loading weather...")

    self.worker = WeatherWorker(city_name, api_key, self.unit_mode)
    self.worker.succeeded.connect(self.show_weather)
    self.worker.failed.connect(self.show_error)
    self.worker.finished.connect(lambda: self.fetch_button.setEnabled(True))
    self.worker.start()

def display_temp(self, temp):
    if self.unit_mode == "standard": # API temperature is Kelvin
        return temp * 9 / 5
    return temp

def temperature_unit(self):
    return {"metric": "°C", "imperial": "°F", "standard": "°R"}[self.unit_mode]

def show_weather(self, current, forecast):
    condition = current["weather"][0]["description"]
    detailed = condition.capitalize()

    now = datetime.now(timezone.utc).timestamp()
    is_day = current["sys"]["sunrise"] <= now < current["sys"]["sunset"]

    filename = weather_icon_filename(condition, is_day)
    self.current_weather_image.load(
        str(get_icon_path(filename))        
    )

    unit = self.temperature_unit()    
    temp = self.display_temp(current['main']['temp'])
    feels_like = self.display_temp(current["main"]["feels_like"])
    
    self.current_label.setText(
        f"{current['name']}: {temp:.1f} {unit}\n"
        f"{detailed}\n"
        f"Feels like {feels_like:.1f} {unit}\n"
    )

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

    self.forecast_list.clear()

    for date in sorted(days)[:5]:
        day = days[date]
        high = max(day["temps"])
        low = min(day["temps"])

        forecast_condition, forecast_is_day = Counter(day["icons"]).most_common(1)[0][0]
        display_condition = forecast_condition.capitalize()

        filename = weather_icon_filename(forecast_condition, forecast_is_day)
        icon = load_icon(filename)

        row_text = (
            f"{date.strftime('%a %b-%d')}   "
            f"{high:>7.1f} {unit}   "
            f"{low:>7.1f} {unit}   "
            f"{display_condition}"
        )

        self.forecast_list.addItem(QListWidgetItem(icon, row_text))

def show_error(self, message):
    self.current_label.setText("Could not load weather.")
    QMessageBox.critical(self, "Weather Request Failed", message)