# Standard library imports
import sys

# Third-party imports
from PyQt6.QtCore import QSettings
from PyQt6.QtWidgets import QApplication

# Local library imports
from ui.windows.main_window import MainWindow
from ui.managers.theme_manager import ThemeManager
from ui.widgets.images import load_icon

def main():
    """Starting function for every program."""
    app = QApplication(sys.argv)

    settings = QSettings("YourName", "DesktopWeather")
    theme = settings.value("theme", "light", type=str)

    ThemeManager.theme_manager(app, theme)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()