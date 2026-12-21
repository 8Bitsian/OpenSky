# Third-party imports
from PyQt6.QtCore import QSettings, QTimer
from PyQt6.QtWidgets import QMainWindow, QWidget

# Local library imports
from ui.controllers.main_controller import MainController

from ui.widgets.images import (load_icon,
                               create_current_weather_image,
                               create_forecast_weather_image)

from ui.widgets.buttons import (create_theme_button,
                                create_settings_button)

from ui.widgets.labels import (create_app_title,
                               create_city_name,
                               create_main_temp,
                               create_description,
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
        self.setFixedSize(625, 650)
        MainController.center_on_screen(self)

        # Basic settings window 
        self.settings = QSettings("YourName", "DesktopWeather")

        # Saved theme value
        self.ui_theme = self.settings.value("theme", "light", type=str)

        # Set the window icon (Image sourced from https://feathericons.com/)
        window_icon = load_icon("drizzle.svg", self.ui_theme)
        self.setWindowIcon(window_icon)
        
        # Create a generic widget for the layout manager
        central_widget = QWidget(self)
        central_widget.setObjectName("main_background")

        # Create main window title label object
        self.main_title = create_app_title(central_widget)
        # Create theme button object
        self.theme_button = create_theme_button(
            central_widget, ui_theme=self.ui_theme
        )
        # Create settings button object
        self.settings_button = create_settings_button(
            central_widget, ui_theme=self.ui_theme
        )

        # Create main weather-state svg object
        self.current_image = create_current_weather_image(central_widget, "drizzle.svg", ui_theme=self.ui_theme)
        # Create main city name label object
        self.city_name_label = create_city_name(central_widget)
        # Create main current temperature label object
        self.main_temp_label = create_main_temp(central_widget)
        # Create main weather description label object
        self.main_desc_label = create_description(central_widget)

        self.forecast_tiles = []
        for tile in range(5):
            tile_container = QWidget(central_widget)

            self.forecast_tiles.append({
                "container": tile_container,
                # Create five-day weather icon svg object
                "forecast_icon": create_forecast_weather_image(tile_container, "drizzle.svg", tile),
                # Create five-day forecast date label object
                "forecast_date": create_forecast_date(tile_container),
                # Create five-day high temperature label object
                "forecast_high": create_forecast_high(tile_container),
                # Create five-day low temperature label object
                "forecast_low": create_forecast_low(tile_container),

            })

        # Create dictionary of main widgets
        main_widgets = {
            "main_title": self.main_title,
            "theme_button": self.theme_button,
            "settings_button": self.settings_button,
            "current_image": self.current_image,
            "city_title": self.city_name_label,
            "main_temp": self.main_temp_label,
            "main_desc": self.main_desc_label,
            "forecast_tiles": self.forecast_tiles,
        }

        self.controller = MainController(self, self.settings, main_widgets)

        # Apply the main layout manager to main widget dictionary
        create_main_layout(central_widget, main_widgets)
        self.setCentralWidget(central_widget)

        self.theme_button.clicked.connect(self.controller.switch_theme)
        self.settings_button.clicked.connect(self.controller.open_settings)
        
        # Fetch automatically when saved API key and city are present
        if self.settings.value("api_key") and self.settings.value("city"):
            QTimer.singleShot(0, self.controller.fetch_weather)