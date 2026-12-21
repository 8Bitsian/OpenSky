# Third party imports
from PyQt6.QtWidgets import QLabel

def create_label(parent, object_name, text=""):
    """Create the label widget object w/specified paramters"""
    # Create label object
    label = QLabel(text, parent)
    # Set object name for reference in style sheet
    label.setObjectName(object_name)
    # Return label object to method
    return label

def create_app_title(parent):
    """Create the app title label widget for the program."""
    return create_label(parent, "app_title", "OpenSky")

def create_dialog_title(parent):
    """Create the dialog title label widget for the program."""
    return create_label(parent, "dialog_title", "Settings")

def create_city_name(parent):
    """Create the city name label widget for current city selected."""
    return create_label(parent, "city_label", "No city selected.")

def create_main_temp(parent):
    """Create the temperature label widget for current temp."""
    return create_label(parent, "temp_label", "--")

def create_description(parent):
    """Create the description label widget for the current state of weather."""
    return create_label(parent, "desc_label", "No data found.")

def create_forecast_icon(parent):
    """Create the icon label widget for the five-day forecast."""
    return create_label(parent, "forecast_icon_label", "---")

def create_forecast_date(parent):
    """Create the date label widget for the five-day forecast day of week."""
    return create_label(parent, "forecast_date", "---")

def create_forecast_high(parent):
    """Create the high temperature label widget for five-day forecast."""
    return create_label(parent, "forecast_high", "--")

def create_forecast_low(parent):
    """Create the low temperature label widget for five-day forecast."""
    return create_label(parent, "forecast_low", "--")