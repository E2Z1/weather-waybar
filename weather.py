#!/usr/bin/env python
import json
import requests

# Get Location through IP address
loc = requests.get("http://ipinfo.io/json")
loc = loc.json()

# Fetch weather data
weather = requests.get("https://api.open-meteo.com/v1/forecast?"
                       f"latitude={loc.get('loc').split(',')[0]}&longitude={loc.get('loc').split(',')[1]}&"
                       "hourly=precipitation_probability,uv_index,temperature_2m&"
                       "current=temperature_2m,wind_speed_10m,apparent_temperature,relative_humidity_2m&timezone=auto&"
                       "forecast_days=1").json()

# Returns the data with the unit
def getStringValue(time, name):
    return str(weather.get(time).get(name))+weather.get(time+"_units").get(name)

temp = getStringValue("current", "temperature_2m")

apparent_temp = f"Feels like {getStringValue('current', 'apparent_temperature')}"

max_temp = str(max(weather.get('hourly').get('temperature_2m')))+weather.get("current_units").get("temperature_2m")
min_temp = str(min(weather.get('hourly').get('temperature_2m')))+weather.get("current_units").get("temperature_2m")
min_max_temp = f"  {min_temp}\t  {max_temp}"

wind_speed = f"༄  {getStringValue('current','wind_speed_10m')}"

humidity = f"Humidity:  {getStringValue('current', 'relative_humidity_2m')}"

# Format the prediction like a table
current_hour = int(weather.get("current").get("time").split("T")[1].split(":")[0])
time_prediction = f" {'\t'.join(list(map(lambda x: str(x)+':00', range(current_hour, current_hour+6))))}"
temp_prediction = f" {'\t'.join(list(map(lambda x: str(x)+'°C', (weather.get('hourly').get('temperature_2m')[i] for i in range(current_hour, current_hour+6)))))}"
rain_prediction = f" {'\t'.join(list(map(lambda x: str(x)+'%', (weather.get('hourly').get('precipitation_probability')[i] for i in range(current_hour, current_hour+6)))))}"
uvi_prediction = f"☀ {'\t'.join(list(map(str, (weather.get('hourly').get('uv_index')[i] for i in range(current_hour, current_hour+6)))))}"

tooltip = f"<span size='xx-large'>{temp}\t{loc.get('city')}</span>\n"\
          f"<i>{apparent_temp}</i>\n"\
          f"<big>{min_max_temp}</big>\n"\
          f"<span>{wind_speed}\t{humidity}</span>\n"\
          f"<span>{time_prediction}</span>\n"\
          f"<i>{temp_prediction}</i>\n"\
          f"<i>{rain_prediction}</i>\n"\
          f"<i>{uvi_prediction}</i>"

waybar_data = {
    "text": temp,
    "alt": loc.get("city"),
    "tooltip": tooltip,
}
print(json.dumps(waybar_data))
