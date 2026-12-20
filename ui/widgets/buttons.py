# Third party imports
from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import (
    QButtonGroup,
    QDialogButtonBox,
    QPushButton,
    QRadioButton
)

# Local library imports
from ui.widgets.images import load_icon

def create_button(
    parent,
    object_name,
    on_click=None,
    text="",
    icon_filename=None,
    ui_theme="light",
    icon_size=(32, 32)
):
    """Create a button object w/specific parameters"""
    # Create button object
    button = QPushButton(text, parent)
    # Set object name for reference in style sheet
    button.setObjectName(object_name)

    # Connect the icon file to a module
    if icon_filename is not None:
        button.setProperty("iconFileName", icon_filename)
        button.setIcon(load_icon(icon_filename, ui_theme))
        button.setIconSize(QSize(*icon_size))
        
    # Connect the button object to a module when clicked
    if on_click is not None:
        button.clicked.connect(on_click)

    return button

def create_radio_button(parent, object_name, text="", ui_theme="light"):
    """Create a radio button object w/specific parameters"""
    radio = QRadioButton(text, parent)
    radio.setObjectName(object_name)
    
    return radio

def create_theme_button(parent, switch_theme=None, ui_theme="light"):
    """Create the theme button to enter the city name."""
    return create_button(
        parent,
        "theme_button",
        on_click=switch_theme,
        icon_filename="mode.svg",
        ui_theme=ui_theme,
    )

def create_settings_button(parent, open_settings=None, ui_theme="light"):
    """Create the settings button to enter the city name."""
    return create_button(
        parent,
        "settings_button",
        on_click=open_settings,
        icon_filename="settings.svg",
        ui_theme=ui_theme
    )

def create_celsius_button(parent, ui_theme="light"):
    """ Create the celsius unit radio button."""
    return create_radio_button(
        parent,
        "celsius_button",
        "Celsius",
        ui_theme=ui_theme
    )

def create_fahrenheit_button(parent, ui_theme="light"):
    """ Create the fahrenheit unit radio button."""
    return create_radio_button(
        parent,
        "fahrenheit_button",
        "Fahrenheit",
        ui_theme=ui_theme
    )

def create_kelvin_button(parent, ui_theme="light"):
    """ Create the kelvin unit radio button."""
    return create_radio_button(
        parent,
        "kelvin_button",
        "Kelvin",
        ui_theme=ui_theme
    )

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

def create_settings_dialog_buttons(parent, ui_theme="light"):
    """Create Save and Cancel buttons for a settings dialog window."""
    button_box = QDialogButtonBox(
        QDialogButtonBox.StandardButton.Save
        | QDialogButtonBox.StandardButton.Cancel,
        parent,
    )

    icon_size = QSize(24, 24)

    save_button = button_box.button(QDialogButtonBox.StandardButton.Save)
    save_button.setProperty("iconFileName", "save.svg")
    save_button.setIcon(load_icon("save.svg", ui_theme))
    save_button.setIconSize(icon_size)

    cancel_button = button_box.button(QDialogButtonBox.StandardButton.Cancel)
    cancel_button.setProperty("iconFileName", "cancel.svg")
    cancel_button.setIcon(load_icon("cancel.svg", ui_theme))
    cancel_button.setIconSize(icon_size)

    return button_box