# Standard library imports
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Third-party imports
from PyQt6.QtWidgets import ( 
    QApplication,
    QListWidgetItem,
    QMessageBox,
    QDialog
)

# Local-library imports
from services.weather_worker import WeatherWorker
from ui.dialogs.settings_window import SettingsWindow
from ui.widgets.images import (
    get_icon_path,
    load_icon,
    weather_icon_filename
)

class MainController:
    def __init__(self, window, settings, widgets):
        self.window = window
        self.settings = settings

        self.city_title = widgets["city_title"]
        self.main_temp = widgets["main_temp"]
        self.main_desc = widgets["main_desc"]
        self.current_image = widgets["current_image"]
        self.forecast_list = widgets["forecast_list"]
        self.fetch_button = widgets["fetch_button"]

        self.unit_mode = settings.value("unit", "metric")
        if self.unit_mode not in ("metric", "imperial", "standard"):
            self.unit_mode = "metric"

        self.theme_mode = settings.value("theme", "light")
        if self.theme_mode not in ("dark"):
            self.theme_mode = "light"

        self.worker = None

    def fetch_weather(self):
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

        self.fetch_button.setEnabled(False)
        self.city_title.setText("Loading weather...")
        self.forecast_list.clear()

        self.worker = WeatherWorker(city_name, api_key, self.unit_mode)
        self.worker.succeeded.connect(self.show_weather)
        self.worker.failed.connect(self.show_error)
        self.worker.finished.connect(
            lambda: self.fetch_button.setEnabled(True)
        )
        self.worker.start()

    def open_settings(self):
        dialog = SettingsWindow(self.settings, self.window)
        if dialog.exec() == QDialog.dialogCode.Accepted:
            self.unit_mode = self.settings.value("units", "metric")
            self.fetch_weather()

    def temperature_unit(self):
        return {
            "metric": "°C",
            "imperial": "°F",
            "standard": "°K"
        }.get(self.unit_mode, "°C")
    
    def display_temp(self, temp):
        return temp
    
    def show_weather(self, current, forecast):
        condition = current["weather"][0]["description"]
        now = datetime.now(timezone.utc).timestamp()
        is_day = current["sys"]["sunrise"] <= now < current["sys"]["sunset"]

        filename = weather_icon_filename(condition, is_day)
        icon_path = get_icon_path(filename)
        self.current_image = load_icon(str(icon_path))

        unit = self.temperature_unit()    
        temp = self.display_temp(current["main"]["temp"])
        feels_like = self.display_temp(current["main"]["feels_like"])
        
        self.city_title.setText(current["name"])
        self.main_temp.setText(f"{temp:.1f} {unit}")
        self.main_desc.setText( f"{condition.capitalize()}\n Feels like {feels_like:.1f} {unit}")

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

            forecast_condition, forecast_is_day = Counter(
                day["icons"]
            ).most_common(1)[0][0]

            display_condition = forecast_condition.capitalize()

            filename = weather_icon_filename(forecast_condition, forecast_is_day)
            icon = load_icon(filename)

            row = (
                f"{date.strftime('%a %b-%d')}   "
                f"{high:>7.1f} {unit}   {low:>7.1f} {unit}   "
                f"{display_condition}"
            )
            self.forecast_list.addItem(QListWidgetItem(icon, row))

    def show_error(self, message):
        self.city_title.setText("Could not load weather.")
        QMessageBox.critical(self.window, "Weather Request Failed", message)

    def apply_theme(self, theme_name):
        project_root = Path(__file__).resolve().parents[2]
        theme_path = project_root / "resources" / "qss" / f"{theme_name}.qss"

        try:
            stylesheet = theme_path.read_text(encoding="utf-8")
        except OSError as error:
            QMessageBox.warning(
                self, "Theme Error", f"Could not load theme:\n{error}"
            )
            return

        app = QApplication.instance()
        if app is not None:
            app.setStyleSheet(stylesheet)
        
        self.theme_mode = theme_name
        self.settings.setValue("theme", theme_name)

    def switch_theme(self):
        next_theme = "dark" if self.theme_mode == "light" else "light"
        self.apply_theme(next_theme)