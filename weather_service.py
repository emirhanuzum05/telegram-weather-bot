import os

import requests

from dotenv import load_dotenv


load_dotenv()


API_KEY = os.getenv("OPENWEATHER_API_KEY")

GEOCODING_URL = "https://api.openweathermap.org/geo/1.0/direct"
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


class WeatherError(Exception):
    pass


def get_coordinates(city):

    if not API_KEY:
        raise WeatherError(
            "OpenWeather API key bulunamadı."
        )

    params = {
        "q": city,
        "limit": 1,
        "appid": API_KEY
    }

    try:

        response = requests.get(
            GEOCODING_URL,
            params=params,
            timeout=10
        )

    except requests.exceptions.Timeout:

        raise WeatherError(
            "Hava durumu servisi biraz uyuyakalmış 😴 "
            "İstek zaman aşımına uğradı."
        )

    except requests.exceptions.ConnectionError:

        raise WeatherError(
            "İnternet bağlantısını göremiyorum aga 📡"
        )


    if response.status_code == 401:

        raise WeatherError(
            "OpenWeather API anahtarında problem var."
        )


    if response.status_code == 429:

        raise WeatherError(
            "API'ye fazla yüklendik 😅 "
            "Biraz bekleyip tekrar dene."
        )


    if response.status_code >= 500:

        raise WeatherError(
            "OpenWeather sunucuları şu an naz yapıyor."
        )


    response.raise_for_status()

    data = response.json()


    if len(data) == 0:

        raise WeatherError(
            f"'{city}' diye bir şehir bulamadım aga 🗺️"
        )


    result = data[0]


    return {
        "name": result["name"],
        "country": result["country"],
        "lat": result["lat"],
        "lon": result["lon"]
    }


def get_weather(city):

    location = get_coordinates(city)


    params = {
        "lat": location["lat"],
        "lon": location["lon"],
        "appid": API_KEY,
        "units": "metric",
        "lang": "tr"
    }


    try:

        response = requests.get(
            WEATHER_URL,
            params=params,
            timeout=10
        )

    except requests.exceptions.Timeout:

        raise WeatherError(
            "Hava durumu servisi cevap vermekte ağırdan alıyor 😴"
        )

    except requests.exceptions.ConnectionError:

        raise WeatherError(
            "İnternet yok gibi aga 📡"
        )


    if response.status_code == 401:

        raise WeatherError(
            "OpenWeather API anahtarında problem var."
        )


    if response.status_code == 429:

        raise WeatherError(
            "Çok fazla istek attık, API yoruldu 😅"
        )


    if response.status_code >= 500:

        raise WeatherError(
            "Hava durumu sunucusu şu an problem yaşıyor."
        )


    response.raise_for_status()

    data = response.json()


    temperature = data["main"]["temp"]

    feels_like = data["main"]["feels_like"]

    humidity = data["main"]["humidity"]

    pressure = data["main"]["pressure"]

    description = data["weather"][0]["description"]

    wind_speed_ms = data["wind"]["speed"]

    clouds = data["clouds"]["all"]

    visibility_m = data.get(
        "visibility",
        0
    )


    return {
        "city": location["name"],

        "country": location["country"],

        "temperature": temperature,

        "feels_like": feels_like,

        "humidity": humidity,

        "pressure": pressure,

        "description": description,

        "wind_kmh": wind_speed_ms * 3.6,

        "clouds": clouds,

        "visibility_km": visibility_m / 1000
    }