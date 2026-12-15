# Third party imports
from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QFormLayout
from PyQt6.QtCore import Qt

# Local library imports
from ui.layouts.main_layout import (create_nav_bar_layout,
                                    create_forecast_layout,
                                    create_tile_layout,
                                    create_fiveday_layout)

from ui.layouts.settings_layout import (create_navbar_layout,
                                        create_input_form_layout,
                                        create_unit_button_layout,
                                        create_settings_button_layout)

def create_main_layout(parent, widgets):
    """
    Create a vertical layout manager for the main window.

    Widgets dictionary order:
        Navigation Bar Group
        0 - main_title label object
        1 - mode_button button object
        2 - settings_button button object
        3 - weather_image svg object (bg for nav bar)

        Current Forecast
        4 - city_title label object
        5 - main_temp label object
        6 - main_desc label object

        Five-Day Forecast (will make 5 layouts side-by-side)
        7 - forecast_icon svg object
        8 - forecast_date label object
        9 - forecast_high label object
        10 - forecast_low label object
    """

    # Create a vertical layout manager for the main layout of the app
    main_layout = QVBoxLayout()
    main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

    # Add the navigation bar to the main layout manager
    main_layout.addLayout(create_nav_bar_layout(widgets))

    # Add the current forecast to the main layout manager
    main_layout.addLayout(create_forecast_layout(widgets))

    # Create the individual tiles and add them to the vertical layout manager
    main_layout.addLayout(create_tile_layout(widgets))

    # Add the next five-day forecast grid to the main layout manager
    main_layout.addLayout(create_fiveday_layout(widgets))

    # Set the layout manager to organize widgets
    parent.setLayout(main_layout)

    return main_layout

def create_settings_layout(parent, widgets):
    """
    Create a form layout manager for the settings window.

    Widgets dictionary order:
        0 - dialog_title label object

        1 - api_textbox lineedit (textbox) object
        2 - city_textbox lineedit object

        3 - celsius (metric) button object
        4 - fahrenheit (imperial) button object
        5 - kelvin (standard) button object

        6 - save button object
        7 - cancel button object
    """
    # Create a vertical layout manager for the main layout of the app
    setting_layout = QVBoxLayout(parent)
    setting_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

    # Add the settings title to the settings layout manager
    setting_layout.addLayout(create_navbar_layout(widgets))

    # Add the current forecast to the settings layout manager
    setting_layout.addLayout(create_input_form_layout(widgets))

    # Add the next five-day forecast to the settings layout manager
    setting_layout.addLayout(create_unit_button_layout(widgets))

    # Add the current detailed forecast to the settings layout manager
    setting_layout.addLayout(create_settings_button_layout(widgets))

    # Set the layout manager to organize widgets
    parent.setLayout(setting_layout)

    return setting_layout