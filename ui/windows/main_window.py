# Third-party imports
from PyQt6.QtCore import QSize, QSettings, QTimer
from PyQt6.QtWidgets import QMainWindow, QWidget, QGridLayout

# Local library imports
from ui.controllers.main_controller import MainController

from ui.widgets.images import (load_icon,
                               create_current_weather_image)

from ui.widgets.buttons import (create_theme_button,
                                create_settings_button)

from ui.widgets.labels import (create_app_title,
                               create_city_name,
                               create_main_temp,
                               create_description,
                               create_forecast_icon,
                               create_forecast_date,
                               create_forecast_high,
                               create_forecast_low)

from ui.layouts.layouts import create_main_layout

class MainWindow(QMainWindow):
    """Creates main application window."""
    def __init__(self):
        super().__init__()

        # Basic main window description
        self.setWindowTitle("OpenSky Weather Forecast")
        self.resize(400, 800)
        # Image sourced from https://feathericons.com/
        self.setWindowIcon(load_icon("drizzle.svg"))
        
        # Basic settings window 
        self.settings = QSettings("YourName", "DesktopWeather")
        
        # Create a generic widget for the layout manager
        central_widget = QWidget(self)
        
        # Create the first row of objects (button row)
        # Put it in a horizontal box layout

        # Create main window title label object
        self.main_title = create_app_title(central_widget)

        # Create theme button object
        self.theme_button = create_theme_button(central_widget)

        # Create settings button object
        self.settings_button = create_settings_button(central_widget)

        # Create the second row of objects (current weather)
        # Put it in a horizontal box layout

        # Create main weather-state svg object
        self.current_image = create_current_weather_image(central_widget, "drizzle.svg")
        self.current_image.setFixedSize(64, 64)

        # Create main city name label object
        self.city_name_label = create_city_name(central_widget)
        # Create main current temperature label object
        self.main_temp_label = create_main_temp(central_widget)
        # Create main weather description label object
        self.main_desc_label = create_description(central_widget)

        # Create the third row of objects (five-day forecast)
        # Put it in a horizontal box layout

        self.forecast_container = QWidget()
        self.forecast_grid = QGridLayout(self.forecast_container)
        self.forecast_grid.setContentsMargins(0, 0, 0, 0)
        self.forecast_grid.setHorizontalSpacing(12)
        self.forecast_grid.setVerticalSpacing(0)

        # Create five-day forecast date label object
        self.forecast_icon = create_forecast_icon(central_widget)
        self.forecast_date = create_forecast_date(central_widget)
        self.forecast_high = create_forecast_high(central_widget)
        self.forecast_low = create_forecast_low(central_widget)

        # Create dictionary of main widgets
        main_widgets = {
            "main_title": self.main_title,
            "theme_button": self.theme_button,
            "settings_button": self.settings_button,
            "current_image": self.current_image,
            "city_title": self.city_name_label,
            "main_temp": self.main_temp_label,
            "main_desc": self.main_desc_label,
            "forecast_container": self.forecast_container,
            "forecast_icon": self.forecast_icon,
            "forecast_grid": self.forecast_grid,
            "forecast_date": self.forecast_date,
            "forecast_high": self.forecast_high,
            "forecast_low": self.forecast_low,
        }

        # Apply the main layout manager to main widget dictionary
        create_main_layout(central_widget, main_widgets)

        self.setCentralWidget(central_widget)

        self.controller = MainController(self, self.settings, main_widgets)

        self.theme_button.clicked.connect(self.controller.switch_theme)
        self.settings_button.clicked.connect(self.controller.open_settings)

        # Fetch automatically when saved API key and city are present
        if self.settings.value("api_key") and self.settings.value("city"):
            QTimer.singleShot(0, self.controller.fetch_weather)