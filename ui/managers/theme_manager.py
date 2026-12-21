# Standard library imports
from pathlib import Path

# Third-party imports
from PyQt6.QtGui import QFontDatabase
from PyQt6.QtWidgets import QMessageBox

# Global constants
THEME_ROOT = Path(__file__).resolve().parents[2] / "resources"

# Fonts were sourced from https://fonts.google.com/
FONTS = {
    "DISPLAY_FONT": "Bungee-Regular.ttf",
    "MONO_FONT": "OxygenMono-Regular.ttf"
}

# Icons were sourced from https://fonts.google.com/icons
ICONS = {
    "@RADIO_UNCHECKED@": "radio-unchecked.svg",
    "@RADIO_CHECKED@": "radio-checked.svg",
}

# Colors were sourced from https://coolors.co/
COLORS = {
    "INK_BLACK": "#0D1221",
    "JET_BLACK": "#1E314A",
    "PALE_SKY": "#D3DFED",
    "BRIGHT_SKY": "#52C4EE",
    "STAR_GOLD": "#FFF07C",
    "SUN_GOLD": "#EFA400"
}

class ThemeManager:
    @staticmethod
    def theme_manager(app, theme_name="light", parent=None):
        """Controls the overall theme for the application when the theme button is switched on/off."""
        try:
            stylesheet = (
                THEME_ROOT / "qss" / f"{theme_name}.qss"
            ).read_text(encoding="utf-8")

            for token, filename in FONTS.items():
                font_path = THEME_ROOT / "fonts" / filename
                font_id = QFontDatabase.addApplicationFont(str(font_path))
                if font_id == -1:
                    raise OSError(f"Could not load font: {font_path}")

                font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
                stylesheet = stylesheet.replace(f"@{token}@", font_family)

            for token, color in COLORS.items():
                stylesheet = stylesheet.replace(f"@{token}@", color)

            ICON_THEME = "dark" if theme_name == "light" else "light"
            ICON_ROOT = THEME_ROOT / "icons" / ICON_THEME

            for token, filename in ICONS.items():
                icon_path = (ICON_ROOT / filename).as_posix()
                stylesheet = stylesheet.replace(token, icon_path)

            app.setStyleSheet(stylesheet)
            return True

        except OSError as error:
            QMessageBox.warning(
                parent, "Theme Error", f"Could not load theme:\n{error}"
            )
            return False