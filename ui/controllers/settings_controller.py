def set_units(self, units):
    self.unit_mode = units
    self.unit_buttons[units].setChecked(True)
    self.settings.setValue("units", units)

def save_settings(self):
    self.settings.setValue("api_key", self.api_input.text().strip())
    self.settings.setValue("city", self.city_input.text().strip())
    self.settings.setValue("units", self.unit_mode)
    self.accept()