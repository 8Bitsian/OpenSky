class SettingsController:
    def __init__(self, settings, api_input, city_input, unit_buttons, dialog):
        self.settings = settings
        self.api_input = api_input
        self.city_input = city_input
        self.unit_buttons = unit_buttons
        self.dialog = dialog
        self.unit_mode = settings.value("units", "metric")

    def set_units(self, units):
        """Change the units of temperature."""
        if units not in self.unit_buttons:
            return

        self.unit_mode = units
        self.unit_buttons[units].setChecked(True)

    def save_settings(self):
        """Save settings values for entire application."""
        self.settings.setValue("api_key", self.api_input.text().strip())
        self.settings.setValue("city", self.city_input.text().strip())
        self.settings.setValue("units", self.unit_mode)
        self.settings.sync()
        self.dialog.accept()