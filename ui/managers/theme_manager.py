# Standard library imports
from pathlib import Path

# Third-party imports
from PyQt6.QtGui import QFontDatabase
from PyQt6.QtWidgets import QMessageBox

# Global constants
THEME_ROOT = Path(__file__).resolve().parents[2] / "resources"
ICON_ROOT = THEME_ROOT / "icons" 

FONTS = {
    "DISPLAY_FONT": "Bungee-Regular.ttf",
    "MONO_FONT": "OxygenMono-Regular.ttf"
}

COLORS = {
    "INK_BLACK": "#0D1221",
    "JET_BLACK": "#1E314A",
    "PALE_SKY": "#D3DFED",
    "STAR_GOLD": "#FFF07C",
    "SUN_GOLD": "#EFA400"
}

class ThemeManager:
    def theme_manager(app, theme_name="light", parent=None):
        try:
            font_families = {}

            for token, filename in FONTS.items():
                font_path = THEME_ROOT / "fonts" / filename
                font_id = QFontDatabase.addApplicationFont(str(font_path))

                if font_id == -1:
                    raise OSError(f"Could not load font: {font_path}")

                font_families[token] = QFontDatabase.applicationFontFamilies(font_id)[0]
                
            qss_path = THEME_ROOT / "qss" / f"{theme_name}.qss"
            stylesheet = qss_path.read_text(encoding="utf-8")

            for token, family in font_families.items():
                stylesheet = stylesheet.replace(f"@{token}@", family)

            for name, color in COLORS.items():
                stylesheet = stylesheet.replace(f"@{name}@", color)

            stylesheet = stylesheet.replace(
                "@RADIO_UNCHEKCED@",
                (ICON_ROOT / theme_name / "radio-unchecked.svg").as_posix()
            )

            stylesheet = stylesheet.replace(
                "@RADIO_CHEKCED@",
                (ICON_ROOT / theme_name / "radio-checked.svg").as_posix()
            )

            app.setStyleSheet(stylesheet)
            return True

        except OSError as error:
            QMessageBox.warning(
                parent, "Theme Error", f"Could not load theme:\n{error}"
            )
            return False