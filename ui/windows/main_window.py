# Third-party imports
from PyQt6.QtCore import QSize, QSettings
from PyQt6.QtWidgets import QMainWindow, QWidget, QListWidget

# Local library imports
from ui.controllers.main_controller import (switch_theme,
                                            open_settings)

from ui.widgets.images import (load_icon,
                               create_current_weather_image)

from ui.widgets.buttons import (create_theme_button,
                                create_settings_button)

from ui.widgets.labels import (create_app_title,
                               create_city_name,
                               create_main_temp,
                               create_description)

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
        self.worker = None
        
        # Basic settings window 
        self.settings = QSettings("YourName", "DesktopWeather")

        # Set basic settings values, automatic light mode and metric
        
        # Create a generic widget for the layout manager
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)
        
        # Create the first row of objects (button row)
        # Put it in a horizontal box layout

        # Create main window title label object
        self.main_title = create_app_title(central_widget)

        # Create theme button object
        self.theme_button = create_theme_button(central_widget)
        self.theme_button.clicked.connect(
            lambda checked=False: switch_theme(self)
        )

        # Create settings button object
        self.settings_button = create_settings_button(central_widget)
        self.settings_button.clicked.connect(
            lambda checked=False: open_settings(self)
        )

        # Create the second row of objects (current weather)
        # Put it in a horizontal box layout

        # Create main weather-state svg object
        self.current_weather_image = create_current_weather_image(central_widget, "drizzle.svg")
        self.current_weather_image.setFixedSize(64, 64)

        # Create main city name label object
        self.city_name_label = create_city_name(central_widget)
        # Create main current temperature label object
        self.main_temp_label = create_main_temp(central_widget)
        # Create main weather description label object
        self.main_desc_label = create_description(central_widget)

        # Create the third row of objects (five-day forecast)
        # Put it in a horizontal box layout

        self.forecast_list = QListWidget()
        self.forecast_list.setIconSize(QSize(32, 32))

        # Create dictionary of main widgets
        main_widgets = {
            "main_title": self.main_title,
            "theme_button": self.theme_button,
            "settings_button": self.settings_button,
            "weather_image": self.current_weather_image,
            "city_title": self.city_name_label,
            "main_temp": self.main_temp_label,
            "main_desc": self.main_desc_label,
            "forecast_list": self.forecast_list,
        }

        # Apply the main layout manager to main widget dictionary
        create_main_layout(central_widget, main_widgets)