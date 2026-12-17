# Standard library imports
from pathlib import Path

# Third-party imports
from PyQt6.QtGui import QFontDatabase
from PyQt6.QtWidgets import QApplication, QMessageBox

# Global constants
THEME_PATH = Path(__file__).resolve().parents[2] / "resources"

class ThemeManager:
    def theme_manager(app, theme_name="dark", parent=None):
        font_names = (
            "Bungee-Regular.ttf",
            "ClimateCrisis-Regular.ttf",
            "OxygenMono-Regular.ttf"
        )

        try:
            for name in font_names:
                font_path = THEME_PATH / "fonts" / name
                font_id = QFontDatabase.addApplicationFont(str(font_path))

                if font_id == -1:
                    raise OSError(f"Could not load font: {font_path}")

            qss_path = THEME_PATH / "qss" / f"{theme_name}.qss"
            stylesheet = qss_path.read_text(encoding="utf-8")

        except OSError as error:
            QMessageBox.warning(
                parent, "Theme Error", f"Could not load theme:\n{error}"
            )
            return False

        app.setStyleSheet(stylesheet)
        return True