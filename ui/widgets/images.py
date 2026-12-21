# Standard library imports
from pathlib import Path

# Third party imports
from PyQt6.QtCore import QSize
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QSizePolicy
from PyQt6.QtSvgWidgets import QSvgWidget

# Global variables
THEME_ROOT = Path(__file__).resolve().parents[2] / "resources" / "icons"

def get_icon_path(filename, ui_theme="light"):
    """Return the path to an icon."""
    icon_theme = "dark" if ui_theme == "light" else "light"
    return THEME_ROOT / icon_theme / filename

def load_icon(filename, ui_theme="light"):
    """Load an SVG file path as a QIcon widget."""
    icon_path = get_icon_path(filename, ui_theme)
    icon = QIcon(str(icon_path))

    if not icon_path.is_file() or icon.isNull():
        raise FileNotFoundError(f"Could not load icon: {icon_path}")

    return icon

def create_svg_widget(parent, filename, object_name, width, height, ui_theme="light"):
    """Create an SVG widget w/specified parameters."""
    svg_path = get_icon_path(filename, ui_theme)
    
    if not svg_path.is_file():
        raise FileNotFoundError(f"SVG not found at: {svg_path}")

    svg = QSvgWidget(parent)
    svg.load(str(svg_path))
    svg.setProperty("iconFileName", filename)
    svg.setObjectName(object_name)
    svg.setFixedSize(QSize(width, height))
    svg.setSizePolicy(
        QSizePolicy.Policy.Fixed,
        QSizePolicy.Policy.Fixed
    )

    return svg

def reload_svg_widgets(root_widget, ui_theme):
    """Relaod SVG icons for current and five-day forecast weather conditions."""
    for svg in root_widget.findChildren(QSvgWidget):
        filename = svg.property("iconFileName")
        if filename:
            svg.load(str(get_icon_path(filename, ui_theme)))

def reload_button_icons(buttons, ui_theme):
    """Relaod SVG icons on utility buttons that have an iconFileName property."""
    for button in buttons:
        filename = button.property("iconFileName")
        if filename:
            button.setIcon(load_icon(filename, ui_theme))

def create_current_weather_image(parent, filename, ui_theme="light"):
    """Create a SVG image for current weather conditions."""
    return create_svg_widget(parent, filename, "current_weather_image", 180, 180, ui_theme)

def create_forecast_weather_image(parent, filename, day_index, ui_theme="light"):
    """Create a SVG image for forecast day conditions"""
    return create_svg_widget(parent, filename, "forecast_weather_image", 64, 64, ui_theme)

def weather_icon_filename(condition, is_day=True):
    """Determine which SVG widget to load depending on the weather condition."""
    condition = condition.lower()

    if "thunder" in condition:
        return "thunderstorm.svg"
    if "drizzle" in condition:
        return "drizzle.svg"
    if any(word in condition for word in ("rain", "squalls")):
        return "rainy.svg"
    if "snow" in condition:
        return "snowy.svg"
    if any(word in condition for word in ("mist", "haze", "fog")):
        return "foggy.svg"
    if any(word in condition for word in ("few clouds", "scattered clouds", "broken clouds")):
        return "partly-cloudy-day.svg" if is_day else "partly-cloudy-night.svg"
    if "overcast" in condition:
        return "cloudy.svg"
    if "clear sky" in condition:
        return "clear-day.svg" if is_day else "clear-night.svg"

    return "drizzle.svg"