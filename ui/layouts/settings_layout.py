# Third party imports
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFormLayout, QHBoxLayout, QVBoxLayout

# Global variables
CENTER = Qt.AlignmentFlag.AlignCenter

def add_widgets(layout, widgets, *names, alignment=None):
    """Add named widgets to a layout, optionally with a shared alignment."""
    for name in names:
        widget = widgets[name]
        if alignment is None:
            layout.addWidget(widget)
        else:
            layout.addWidget(widget, alignment)

def create_navbar_layout(widgets):
    """Call the add_widgets() function to create a horizontal layout manager for a navigation bar."""
    # Create a horizontal layout manager for the navigation bar
    nav_bar = QHBoxLayout()
    
    # Create settings dialog box title label object
    nav_bar.addWidget(widgets["dialog_title"], alignment=CENTER)

    # Add the navigation bar to the settings layout manager
    return nav_bar

def create_input_form_layout(widgets):
    """Call the add_widgets() function to create a form layout manager for the api key and city name input."""
    # Create a form layout manager for the input layout bar
    fields = QFormLayout()

    fields.addRow("  API key: ", widgets["api_input"])
    fields.addRow("City name: ", widgets["city_input"])

    return fields

def create_unit_button_layout(widgets):
    """Call the add_widgets() function to create a horizontal layout manager for the temeprature unit."""
    # Create a horizontal layout manager for the unit buttons bar
    unit_buttons = QHBoxLayout()
    
    # Create settings dialog box title label object
    for unit in ("metric", "imperial", "standard"):
        button = widgets["unit_buttons"].get(unit)
        if button is not None:
            unit_buttons.addWidget(button)
    
    # Add the unit buttons to the settings layout manager
    return unit_buttons

def create_settings_button_layout(widgets):
    """Call the add_widgets() function to create a horizontal layout manager for the save and cancel buttons."""
    # Create a horizontal layout manager for the settings buttons bar
    settings_buttons = QHBoxLayout()

    settings_buttons.addWidget(widgets["dialog_buttons"])

    # Add the settings buttons to the settings layout manager
    return settings_buttons