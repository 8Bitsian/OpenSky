# Third party imports
from PyQt6.QtWidgets import (
    QButtonGroup,
    QDialogButtonBox,
    QPushButton,
    QRadioButton
)

def create_button(parent, object_name, on_click=None, text=""):
    """Create a button object w/specific parameters"""
    # Create button object
    button = QPushButton(text, parent)
    # Set object name for reference in style sheet
    button.setObjectName(object_name)

    # Connect the button object to a module when clicked
    if on_click is not None:
        button.clicked.connect(on_click)

    return button

def create_radio_button(parent, object_name, text=""):
    """Create a radio button object w/specific parameters"""
    # Create button object
    radio = QRadioButton(text, parent)
    # Set object name for reference in style sheet
    radio.setObjectName(object_name)

    return radio

def create_theme_button(parent, switch_theme=None):
    """Create the city input submit button to enter the city name."""
    return create_button(parent, "theme_button", switch_theme)

def create_settings_button(parent, open_settings=None):
    """Create the city input submit button to enter the city name."""
    return create_button(parent, "settings_button", open_settings)

def create_api_submit(parent, on_submit_click=None):
    """Create the city input submit button to enter the city name."""
    return create_button(parent, "api_submit_button", on_submit_click, "Submit")

def create_city_submit(parent, on_submit_click=None):
    """Create the city input submit button to enter the city name."""
    return create_button(parent, "city_submit_button", on_submit_click, "Submit")

def create_celsius_button(parent):
    """ Create the celsius unit radio button."""
    return create_radio_button(parent, "celsius_button", "Celsius")

def create_fahrenheit_button(parent):
    """ Create the fahrenheit unit radio button."""
    return create_radio_button(parent, "fahrenheit_button", "Fahrenheit")

def create_kelvin_button(parent):
    """ Create the kelvin unit radio button."""
    return create_radio_button(parent, "kelvin_button", "Kelvin")

def create_unit_group(parent, buttons, on_unit_change=None):
    """ Create the temperature-unit radio button group."""

    # Create button group
    group = QButtonGroup(parent)
    group.setExclusive(True)

    unit_ids = {
        "metric": 0,
        "imperial": 1,
        "standard": 2,
    }

    for unit, button in buttons.items():
        group.addButton(button, unit_ids[unit])

    # Connect the button group to a module when clicked
    if on_unit_change is not None:
        group.idClicked.connect(on_unit_change)

    return group

def create_settings_dialog_buttons(parent):
    """Create Save and Cancel buttons for a settings dialog window."""
    return QDialogButtonBox(
        QDialogButtonBox.StandardButton.Save
        | QDialogButtonBox.StandardButton.Cancel,
        parent,
    )

def create_fetch_button(parent):
    return create_button(parent, "fetch_button", text="Refresh")