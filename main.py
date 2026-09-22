# import os
# import requests

# from dotenv import load_dotenv


# load_dotenv()


# API_KEY = os.getenv("OPENWEATHER_API_KEY")

# GEOCODING_URL = "https://api.openweathermap.org/geo/1.0/direct"


# city = input("Şehir gir: ").strip()


# params = {
#     "q": city,
#     "limit": 1,
#     "appid": API_KEY
# }


# response = requests.get(
#     GEOCODING_URL,
#     params=params,
#     timeout=10
# )


# print("Status Code:", response.status_code)

# print(response.text)






# import os
# import requests

# from dotenv import load_dotenv


# load_dotenv()


# API_KEY = os.getenv("OPENWEATHER_API_KEY")

# GEOCODING_URL = "https://api.openweathermap.org/geo/1.0/direct"


# city = input("Şehir gir: ").strip()


# params = {
#     "q": city,
#     "limit": 1,
#     "appid": API_KEY
# }


# response = requests.get(
#     GEOCODING_URL,
#     params=params,
#     timeout=10
# )


# print("Status Code:", response.status_code)


# data = response.json()


# if len(data) == 0:
#     print("Şehir bulunamadı.")

# else:

#     city_data = data[0]

#     name = city_data["name"]
#     country = city_data["country"]
#     latitude = city_data["lat"]
#     longitude = city_data["lon"]

#     print()
#     print("Şehir:", name)
#     print("Ülke:", country)
#     print("Latitude:", latitude)
#     print("Longitude:", longitude)





# import os
# import requests

# from dotenv import load_dotenv


# load_dotenv()


# API_KEY = os.getenv("OPENWEATHER_API_KEY")

# GEOCODING_URL = "https://api.openweathermap.org/geo/1.0/direct"

# WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


# city = input("Şehir gir: ").strip()


# # Şehir adını koordinata çeviriyoruz
# geo_params = {
#     "q": city,
#     "limit": 1,
#     "appid": API_KEY
# }


# geo_response = requests.get(
#     GEOCODING_URL,
#     params=geo_params,
#     timeout=10
# )


# geo_data = geo_response.json()


# if len(geo_data) == 0:
#     print("Şehir bulunamadı.")

# else:

#     city_data = geo_data[0]

#     name = city_data["name"]
#     country = city_data["country"]
#     latitude = city_data["lat"]
#     longitude = city_data["lon"]


#     print()
#     print("Şehir:", name)
#     print("Ülke:", country)
#     print("Latitude:", latitude)
#     print("Longitude:", longitude)


#     # Şimdi koordinatları kullanarak hava durumunu çekiyoruz
#     weather_params = {
#         "lat": latitude,
#         "lon": longitude,
#         "appid": API_KEY,
#         "units": "metric",
#         "lang": "tr"
#     }


#     weather_response = requests.get(
#         WEATHER_URL,
#         params=weather_params,
#         timeout=10
#     )


#     print()
#     print(
#         "Weather Status Code:",
#         weather_response.status_code
#     )

#     print()
#     print(
#         weather_response.json()
#     )






# import os
# import requests

# from dotenv import load_dotenv


# load_dotenv()


# API_KEY = os.getenv("OPENWEATHER_API_KEY")

# GEOCODING_URL = "https://api.openweathermap.org/geo/1.0/direct"

# WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


# city = input("Şehir gir: ").strip()


# # 1) Şehri koordinata çevir
# geo_params = {
#     "q": city,
#     "limit": 1,
#     "appid": API_KEY
# }


# geo_response = requests.get(
#     GEOCODING_URL,
#     params=geo_params,
#     timeout=10
# )


# geo_data = geo_response.json()


# if len(geo_data) == 0:

#     print("Şehir bulunamadı.")

# else:

#     city_data = geo_data[0]

#     name = city_data["name"]
#     country = city_data["country"]
#     latitude = city_data["lat"]
#     longitude = city_data["lon"]


#     # 2) Hava durumunu çek
#     weather_params = {
#         "lat": latitude,
#         "lon": longitude,
#         "appid": API_KEY,
#         "units": "metric",
#         "lang": "tr"
#     }


#     weather_response = requests.get(
#         WEATHER_URL,
#         params=weather_params,
#         timeout=10
#     )


#     weather_data = weather_response.json()


#     # 3) JSON içinden istediğimiz verileri al
#     temperature = weather_data["main"]["temp"]

#     feels_like = weather_data["main"]["feels_like"]

#     humidity = weather_data["main"]["humidity"]

#     pressure = weather_data["main"]["pressure"]

#     description = weather_data["weather"][0]["description"]

#     wind_speed_ms = weather_data["wind"]["speed"]

#     clouds = weather_data["clouds"]["all"]

#     visibility_m = weather_data.get(
#         "visibility",
#         0
#     )


#     # 4) Birim dönüşümleri
#     wind_speed_kmh = wind_speed_ms * 3.6

#     visibility_km = visibility_m / 1000


#     # 5) Sonuçları göster
#     print()
#     print("===== HAVA DURUMU =====")

#     print("Şehir:", name)
#     print("Ülke:", country)

#     print()

#     print(f"Sıcaklık: {temperature:.1f} °C")

#     print(f"Hissedilen: {feels_like:.1f} °C")

#     print(f"Nem: %{humidity}")

#     print(f"Basınç: {pressure} hPa")

#     print(f"Rüzgar: {wind_speed_kmh:.1f} km/h")

#     print(f"Bulutluluk: %{clouds}")

#     print(f"Görüş mesafesi: {visibility_km:.1f} km")

#     print(f"Durum: {description}")




import os
import requests

from dotenv import load_dotenv


load_dotenv()


API_KEY = os.getenv("OPENWEATHER_API_KEY")

GEOCODING_URL = "https://api.openweathermap.org/geo/1.0/direct"
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_coordinates(city):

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

        if response.status_code == 401:
            print("❌ API key geçersiz.")
            return None

        if response.status_code == 429:
            print("❌ Çok fazla API isteği gönderildi.")
            return None

        if response.status_code >= 500:
            print("❌ OpenWeather sunucusunda problem var.")
            return None

        response.raise_for_status()

        data = response.json()

        if len(data) == 0:
            print("❌ Şehir bulunamadı.")
            return None

        city_data = data[0]

        return {
            "name": city_data["name"],
            "country": city_data["country"],
            "lat": city_data["lat"],
            "lon": city_data["lon"]
        }

    except requests.exceptions.Timeout:

        print("❌ API isteği zaman aşımına uğradı.")

    except requests.exceptions.ConnectionError:

        print("❌ İnternet bağlantısı yok.")

    except requests.exceptions.RequestException as error:

        print(
            "❌ API isteğinde hata oluştu:",
            error
        )

    return None


def get_weather(latitude, longitude):

    params = {
        "lat": latitude,
        "lon": longitude,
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

        if response.status_code == 401:
            print("❌ API key geçersiz.")
            return None

        if response.status_code == 429:
            print("❌ Çok fazla API isteği gönderildi.")
            return None

        if response.status_code >= 500:
            print("❌ Hava durumu sunucusunda problem var.")
            return None

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:

        print("❌ Hava durumu isteği zaman aşımına uğradı.")

    except requests.exceptions.ConnectionError:

        print("❌ İnternet bağlantısı yok.")

    except requests.exceptions.RequestException as error:

        print(
            "❌ API isteğinde hata oluştu:",
            error
        )

    return None


def display_weather(city_data, weather_data):

    temperature = weather_data["main"]["temp"]

    feels_like = weather_data["main"]["feels_like"]

    humidity = weather_data["main"]["humidity"]

    pressure = weather_data["main"]["pressure"]

    description = weather_data["weather"][0]["description"]

    wind_speed_ms = weather_data["wind"]["speed"]

    clouds = weather_data["clouds"]["all"]

    visibility_m = weather_data.get(
        "visibility",
        0
    )

    wind_speed_kmh = wind_speed_ms * 3.6

    visibility_km = visibility_m / 1000


    print()
    print("===== 🌦️ HAVA DURUMU =====")
    print()

    print(
        f"📍 {city_data['name']}, "
        f"{city_data['country']}"
    )

    print()

    print(
        f"🌡️ Sıcaklık: "
        f"{temperature:.1f} °C"
    )

    print(
        f"🤔 Hissedilen: "
        f"{feels_like:.1f} °C"
    )

    print(
        f"💧 Nem: "
        f"%{humidity}"
    )

    print(
        f"🌬️ Rüzgar: "
        f"{wind_speed_kmh:.1f} km/h"
    )

    print(
        f"🔵 Basınç: "
        f"{pressure} hPa"
    )

    print(
        f"☁️ Bulutluluk: "
        f"%{clouds}"
    )

    print(
        f"👁️ Görüş mesafesi: "
        f"{visibility_km:.1f} km"
    )

    print(
        f"🌤️ Durum: "
        f"{description}"
    )


def main():

    if not API_KEY:

        print(
            "❌ OPENWEATHER_API_KEY bulunamadı."
        )

        return


    city = input(
        "Şehir gir: "
    ).strip()


    if not city:

        print(
            "❌ Şehir adı boş bırakılamaz."
        )

        return


    city_data = get_coordinates(
        city
    )


    if city_data is None:

        return


    weather_data = get_weather(
        city_data["lat"],
        city_data["lon"]
    )


    if weather_data is None:

        return


    display_weather(
        city_data,
        weather_data
    )


if __name__ == "__main__":
    main()