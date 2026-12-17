# Weather App

A simple desktop weather app made with Python and Tkinter. It uses the OpenWeatherMap API to look up current weather by city.

## Features

- Search for a city by name.
- Show temperature, weather description, and humidity.
- Display a message when a city is not found or the API key is invalid.

## Requirements

- Python 3
- Tkinter
- `requests`
- An API key from [OpenWeatherMap](https://openweathermap.org/api)

Install the Python dependency:

```bash
pip install requests
```

## Setup

Add your OpenWeatherMap API key to the `API_KEY` variable near the top of `weather.py`.

## Run

```bash
git clone https://github.com/aliahmadi002/Weather-App.git
cd Weather-App
python weather.py
```

Enter a city name in the app and select **Search**.

## Author

[aliahmadi002](https://github.com/aliahmadi002)
