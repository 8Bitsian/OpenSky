# OpenSky
OpenSky is a desktop weather application that works with the [OpenWeatherMap API](https://openweathermap.org/api) to retrieve and display current weather information for a city selected by the end user.

It is built with Python 3.14 and uses a PyQt6 GUI interface for end users to view current weather conditions and a five day forecast for their selected city.

## Project Status
OpenSky is currently under active development.

The first version of the application is now available and additional features are being planned for future releases.

## Acknowledgements

- [@BroCodez]() on YouTube for providing the 12 hour Python tutorial that included the Weather API Project that started it all.
- [OpenWeatherMap.org]() for providing the real-time weather data that this application is based on.
- [PyQt6]() library and community behind the dveelopment for the graphical user interface framework
- The [Python]() community for useful libraries and documentation
- My [Twitch]() community that watched me learn Python and stayed for the development of this project!

## Preview

![OpenSky Application Preview](resources/images/OpenSky-Light-Mode.png)
![OpenSky Application Preview](resources/images/OpenSky-Dark-Mode.png)

## Features
Here is a currated list of all of the available and planned features included within this application:

### Current Features

- Desktop graphical user interface built with PyQt6
- Retrieve weather data through a personal OpenWeatherMap API Key
- Able to change current city for weather data
- Able to switch between light and dark modes
- Able to convert between Celsius, Fahrenheit, and Kelvin
- Stores settings changes for future sessions
- Displays the current city, temperature, weather condition, and feels like temperature

### Planned Features

- Display additional weather information, including:
  - Wind speed and direction
  - Humidity
  - Air quality
  - Atmospheric pressure
  - Visibility
  - Sunrise and sunset times
- Save multiple cities
- Display current weather conditions for saved cities
- Add customizable application themes

## Technologies

- Python 3.14
- PyQt6 GUI
- QSS
- OpenWeatherMap API
- Requests
- JSON
- HTTP

## Requirements

- Python 3.8 or newer
- An OpenWeatherMap API key
- An active internet connection

### Known Limitations

- An internet connection is required to retrieve weather data
- A valid OpenWeatherMap API key is required*
- Weather data depends on the availability and accuracy of the OpenWeatherMap service
- API request limits may apply depending on the selected OpenWeatherMap plan*

## Installation

1. Clone the repository:
```bash
git clone https://github.com/USERNAME/OpenSky.git
```
2. Navigate to the project directory:
```bash
cd OpenSky
```
3. Create the virtual environment:
```bash
python -m venv venv
```
5. Activate the virtual environment
   - For Windows end users:
   ```bash
   venv\Scripts\activate
   ```
   - For Linux or macOS end users:
   ```bash
   source venv/bin/activate
   ```
6. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## OpenWeatherMap API Key Setup

OpenSky requires an API Key from OpenWeatherMap to retrieve weather data

1. Create an account on [OpenWeatherMap API](https://openweathermap.org/api)
2. Generate an API key from your account dashboard
3. Configure the key according to the application's setup instructions
4. Start OpenSky

## Running the Application

Run the application with:
```bash
python main.py
```

## Contributing

If you would also like to add to this project, suggestions, bug reports, and contributions are welcome!

Feel free to follow the steps below to have your tweaks added to the project:

1. Fork the repository
2. Create a feature branch
```bash
git checkout -b feature/your-feature-name
```
3. Commit your changes
```bash
git commit -m "Add your feature description"
``*
```
4. Push the branch*
```bash
git push origin feature/your-feature-name
```
5. Open a pull request*

## License

OpenSky is licensed under the GNU General Public License v3.0.

See the [LICENSE](LICENSE) file for the complete license text.

This project uses PyQt6, which is available under the GNU GPL or a commercial license. OpenSky is distributed as an open-source GPL-licensed application.