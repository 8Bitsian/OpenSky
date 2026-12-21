# Third-party imports
from PyQt6.QtWidgets import ( 
    QWidget,
    QDialog,
)

# Local library imports
from ui.widgets.images import load_icon

from ui.controllers.settings_controller import SettingsController

from ui.widgets.images import load_icon

from ui.widgets.labels import create_dialog_title

from ui.widgets.buttons import (create_celsius_button,
                                create_fahrenheit_button,
                                create_kelvin_button,
                                create_unit_group,
                                create_settings_dialog_buttons)

from ui.widgets.lineedits import (create_api_input,
                                  create_city_input)

from ui.layouts.layouts import create_settings_layout

class SettingsWindow(QDialog):
    """Creates settings dialog for the weather application."""
    def __init__(self, settings, parent=None):
        super().__init__(parent)
        self.settings = settings

        # Basic main window description
        self.setWindowTitle("OpenSky Settings")
        self.setFixedSize(320, 220)

        # Center settings window on top of the main window
        if parent is not None:
            dialog_frame = self.frameGeometry()
            dialog_frame.moveCenter(parent.frameGeometry().center())
            self.move(dialog_frame.topLeft())

        # Saved theme value
        self.ui_theme = self.settings.value("theme", "light", type=str)

        # Image sourced from https://feathericons.com/
        window_icon = load_icon("drizzle.svg", self.ui_theme)
        self.setWindowIcon(window_icon)

        # Create a generic widget for the layout manager
        central_widget = QWidget(self)
        central_widget.setObjectName("settings_background")
        
        # Create settings window title label object
        self.dialog_title = create_dialog_title(central_widget)

        # Create the first row of objects (text field row)
        # Put it in a form layout

        # Create api key line edit field object
        self.api_input = create_api_input(central_widget)

        # Create city name line edit field object
        self.city_input = create_city_input(central_widget)

        self.api_input.setText(str(settings.value("api_key", "") or ""))
        self.city_input.setText(str(settings.value("city", "") or ""))

        # Create the second row of objects (unit buttons row)
        # Put it in a horizontal box layout

        # Create the radio button objects
        self.c_unit_button = create_celsius_button(central_widget)
        self.f_unit_button = create_fahrenheit_button(central_widget)
        self.k_unit_button = create_kelvin_button(central_widget)

        self.unit_options = {
            "metric": self.c_unit_button,
            "imperial": self.f_unit_button,
            "standard": self.k_unit_button,
        }

        self.unit_group = create_unit_group(
            central_widget,
            self.unit_options
        )

        # Create the third row of objects (commit buttons row)
        # Put it in a horizontal box layout
        self.controller = SettingsController(
            settings=settings,
            api_input=self.api_input,
            city_input=self.city_input,
            unit_buttons=self.unit_options,
            dialog=self,
        )

        unit_by_id = {
            0: "metric",
            1: "imperial",
            2: "standard"
        }

        self.unit_group.idClicked.connect(
            lambda button_id: self.controller.set_units(unit_by_id[button_id])
        )

        if self.controller.unit_mode not in self.unit_options:
            self.controller.unit_mode = "metric"

        self.unit_options[self.controller.unit_mode].setChecked(True)

        self.dialog_buttons = create_settings_dialog_buttons(self, ui_theme=self.ui_theme)
        self.dialog_buttons.accepted.connect(self.controller.save_settings)
        self.dialog_buttons.rejected.connect(self.reject)

        # Create dictionary of setting widgets
        settings_widgets = {
            "dialog_title": self.dialog_title,
            "api_input": self.api_input,
            "city_input": self.city_input,
            "unit_buttons": self.unit_options,
            "dialog_buttons": self.dialog_buttons
        }

        # Apply the settings layout manager to setting widget dictionary
        create_settings_layout(central_widget, settings_widgets)