# weather-waybar
A waybar module, displaying the current weather based on your location without the need for API keys

It uses ipinfo.io to get location data which is used for api.open-meteo.com to get the weather data.

It shows the current temperature, what it feels like, the daily min and max temperature, the wind speed, the humidity and forecasts for the temperature, the precipitation probability and the UV index.

## Preview
![preview](preview.png)

## Waybar
A waybar module can be created with the following text:
```json
    "custom/weather": {
        "exec": "/path/to/weather.py",
        "restart-interval": 1000,
        "return-type": "json",
        "format": "{}",
        "format-alt": "{alt}"
    },
```
