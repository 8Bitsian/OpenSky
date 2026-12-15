# Third party imports
from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QGridLayout
from PyQt6.QtCore import Qt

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

def create_nav_bar_layout(widgets):
    """Create a horizontal layout manager for a navigation bar."""
    # Create a horizontal layout manager for the navigation bar
    nav_bar = QHBoxLayout()

    # Create light/dark mode button object
    nav_bar.addWidget(widgets["theme_button"])
    nav_bar.addStretch()
    
    # Create app title label object
    nav_bar.addWidget(widgets["main_title"], alignment=CENTER)
    nav_bar.addStretch()

    # Create settings button object
    set_button = widgets["settings_button"]
    nav_bar.addWidget(set_button)
    
    # Create the background image object

    # Add the navigation bar to the main layout manager
    return nav_bar

def create_forecast_layout(widgets):
    """Call the add_widgets function to create a vertical layout manager for the current weather forecast."""
    # Create a vertical layout manager for the current forecast information
    current_forecast = QVBoxLayout()
    current_forecast.setAlignment(CENTER)

    # Call the add_widgets function to create the label objects
    add_widgets(current_forecast,
                widgets,
                "city_title",   # Create the city name title label object
                "current_image", # Create the main current weather image object
                "main_temp",    # Create the main currrent temperature label object
                "main_desc",    # Create the current weather description label object
                alignment=CENTER)

    return current_forecast

def create_tile_layout(widgets):
    """Create a grid box layout manager for the tiles in the five-day forecast."""
    tile_layout = QGridLayout()
    tile_layout.setContentsMargins(0, 0, 0, 0)
    tile_layout.setHorizontalSpacing(12)
    tile_layout.setVerticalSpacing(0)

    tile_layout.addWidget(widgets["forecast_icon"], 0, 0)
    tile_layout.addWidget(widgets["forecast_date"], 1, 0)
    tile_layout.addWidget(widgets["forecast_high"], 0, 1)
    tile_layout.addWidget(widgets["forecast_low"], 1, 1)

    return tile_layout

def create_fiveday_layout(widgets):
    """Create a vertical layout manager for the grid five-day forecast."""
    forecast_layout = QHBoxLayout()
    forecast_layout.setContentsMargins(0, 0, 0, 0)

    for tile_widgets in widgets:
        forecast_layout.addLayout(create_tile_layout(widgets))

    return forecast_layout