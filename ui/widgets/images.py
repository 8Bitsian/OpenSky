# Standard library imports
from ui.managers.theme_manager import THEME_ROOT
from pathlib import Path

# Third party imports
from PyQt6.QtCore import QSize
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QSizePolicy
from PyQt6.QtSvgWidgets import QSvgWidget

# Global variables
THEME_ROOT = Path(__file__).resolve().parents[2] / "resources" / "icons"

# Add switch in icon directory pathway if theme is light or dark

def get_icon_path(filename, theme="dark"):
    """Return the path to an icon."""
    return THEME_ROOT / theme / filename

def load_icon(filename):
    """Load an SVG file into as a QIcon."""
    icon_path = get_icon_path(filename)
    icon = QIcon(str(icon_path))

    if icon.isNull():
        print(f"Could not load icon: {icon_path}")

    return icon

def create_svg_widget(parent, filename, object_name, width, height, theme="dark"):
    """Create an SVG Widget w/specified parameters."""
    svg_path = get_icon_path(filename, theme)
    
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

    # if not svg.renderer().isValid():
    #     print(f"Could not load SVG: {svg_path}")
    # else:
    #     print("SVG path:", svg_path)

    return svg

def reload_svg_widgets(root_widget, theme):
    for svg in root_widget.findChildren(QSvgWidget):
        filename = svg.property("iconFilename")
        if filename:
            svg.load(str(get_icon_path(filename, theme)))

def create_current_weather_image(parent, filename):
    """Create a large image for current weather conditions."""
    return create_svg_widget(parent, filename, "current_weather_image", 180, 180)

def create_forecast_weather_image(parent, filename, day_index):
    """Create a small image for forecast day conditions"""
    return create_svg_widget(parent, filename, "forecast_weather_image", 32, 32)

def weather_icon_filename(condition, is_day=True):
    """Determine which svg image to load depending on the weather condition."""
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