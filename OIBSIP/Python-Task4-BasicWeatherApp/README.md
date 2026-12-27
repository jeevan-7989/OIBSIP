# Basic Weather App

A beginner-level Python command-line app that fetches real-time weather data from OpenWeatherMap.

## Requirements

- Python 3.10 or newer
- A free OpenWeatherMap API key

Get an API key at:

```text
https://home.openweathermap.org/users/sign_up
```

## Configure the API key

PowerShell:

```powershell
$env:OPENWEATHERMAP_API_KEY="your-api-key"
```

Command Prompt:

```bat
set OPENWEATHERMAP_API_KEY=your-api-key
```

## Run

```powershell
python weather_app.py
```

Example:

```text
Enter a city name: London

London, GB
Weather: Partly Cloudy
Temperature: 18.2 C
Feels like: 17.6 C
Humidity: 72%
Wind speed: 4.3 m/s
```

## Test

```powershell
python -m unittest -v
```
