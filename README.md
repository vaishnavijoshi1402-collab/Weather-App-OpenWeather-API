# Weather App with OpenWeather API

## Description
A Python-based Weather Application that fetches real-time weather information and a 5-day forecast for any city using the OpenWeather API.

## Features
- Real-time temperature
- Feels-like temperature
- Humidity
- Weather conditions
- Wind speed
- 5-day weather forecast
- City-based weather search
- Error handling for invalid city names and API requests

## Technologies Used
- Python
- Requests
- OpenWeather API
- JSON
- Python-dotenv

## Installation

Install the required libraries:

```bash
pip install requests python-dotenv
```

Create a `.env` file in the project folder and add your API key:

```env
OPENWEATHER_KEY=your_api_key
```

Run the application:

```bash
python weather_app.py
```

## Security
The API key is stored in a `.env` file and is excluded from GitHub using `.gitignore`.

## Developer
Vaishnavi Joshi
