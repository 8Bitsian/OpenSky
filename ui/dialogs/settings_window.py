# Standard library imports
import sys, os, requests
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Third-party imports
from PyQt6.QtCore import QSettings
from PyQt6.QtWidgets import ( 
    QWidget,
    QDialog,
    QDialogButtonBox
)

# Local library imports
from ui.widgets.images import load_icon

from ui.controllers.settings_controller import (set_units,
                                                save_settings)

from ui.widgets.images import (load_icon,
                               create_current_weather_image)

from ui.widgets.buttons import (create_celsius_button,
                                create_fahrenheit_button,
                                create_rankine_button)

from ui.widgets.lineedits import (create_api_input,
                                  create_city_input)

from ui.layouts.layouts import create_settings_layout

class SettingsWindow(QDialog):
    """Creates main application window."""
    def __init__(self, settings, parent=None):
        super().__init__()

        # Basic main window description
        self.setWindowTitle("OpenSky - Settings")
        self.resize(400, 100)
        # Image sourced from https://feathericons.com/
        self.setWindowIcon(load_icon("settings.svg"))
        self.settings = QSettings("YourName", "DesktopWeather")

        # Set basic settings values, automatic light mode and metric
        
        # Create a generic widget for the layout manager
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)
        
        # Create the first row of objects (text field row)
        # Put it in a form layout

        # Create api key line edit field object
        self.api_input = create_api_input(central_widget)

        # Create city name line edit field object
        self.city_input = create_city_input(central_widget)

        # Create the second row of objects (unit buttons row)
        # Put it in a horizontal box layout

        self.unit_mode = settings.value("units", "metric")

        self.c_unit_button = create_celsius_button(central_widget)
        self.f_unit_button = create_fahrenheit_button(central_widget)
        self.r_unit_button = create_rankine_button(central_widget)

        self.unit_buttons: {
            "metric": self.c_unit_button,
            "imperial": self.f_unit_button,
            "standard": self.r_unit_button,
        }

        for units, button in self.unit_buttons.items():
            button.setCheckable(True)
            button.clicked.connect(lambda checked, units=units: self.set_unit(units))

        self.unit_buttons[self.unit_mode].setChecked(True)

        # Create the third row of objects (commit buttons row)
        # Put it in a horizontal box layout
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save
            | QDialogButtonBox.StandardButton.Cancel
        )

        buttons.accepted.connect(self.save_settings)
        buttons.rejected.connect(self.reject)

        # Create dictionary of setting widgets
        settings_widgets = {
            "setings_title": self.main_title,
            "api_input": self.api_input_lineedit,
            "city_input": self.city_input_lineedit,
        }

        # Apply the settings layout manager to setting widget dictionary
        create_settings_layout(central_widget, settings_widgets)