# Third party imports
from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout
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

def create_fiveday_layout(widgets):
    """Create a vertical layout manager for the next five-day forecast."""
    forecast_layout = QVBoxLayout()
    forecast_layout.addWidget(widgets["forecast_list"])
    return forecast_layout

def create_fiveday_forecast(widgets):
    """Create a vertical layout manager for the grid five-day forecast."""
    forecast_layout = QVBoxLayout()
    forecast_layout.addWidget(widgets["forecast_container"])
    return forecast_layout

    # """Create a horizontal layout manager for the next five-day forecast."""
    # # Create a horizontal layout manager for the row of all 5 daily forecast tiles
    # forecast_row = QHBoxLayout()
    # forecast_row.setSpacing(10)

    # for index in range(5):
    #     # Create a grid layout manager for the individual forecast tiles
    #     tile = QGridLayout()
    #     tile.setSpacing(5)

    #     tile.addWidget(widgets["forecast_day"][index], 0, 0, alignment=CENTER)
    #     tile.addWidget(widgets["forecast_week"][index], 0, 1, alignment=CENTER)
    #     tile.addWidget(widgets["forecast_image"][index], 1, 0, alignment=CENTER)
    #     tile.addWidget(widgets["forecast_temp"][index], 1, 1, alignment=CENTER)

    #     forecast_row.addLayout(tile)

    # return forecast_row