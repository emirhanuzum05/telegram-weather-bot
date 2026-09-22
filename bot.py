# import os

# from dotenv import load_dotenv

# from telegram import Update

# from telegram.ext import (
#     Application,
#     CommandHandler,
#     MessageHandler,
#     ContextTypes,
#     filters
# )


# load_dotenv()


# TELEGRAM_BOT_TOKEN = os.getenv(
#     "TELEGRAM_BOT_TOKEN"
# )


# async def start(
#     update: Update,
#     context: ContextTypes.DEFAULT_TYPE
# ):

#     await update.message.reply_text(
#         "Merhaba 👋\n"
#         "Weather Bot çalışıyor."
#     )


# async def echo(
#     update: Update,
#     context: ContextTypes.DEFAULT_TYPE
# ):

#     message = update.message.text

#     await update.message.reply_text(
#         f"Sen şunu yazdın:\n{message}"
#     )


# def main():

#     if not TELEGRAM_BOT_TOKEN:

#         print(
#             "TELEGRAM_BOT_TOKEN bulunamadı."
#         )

#         return


#     app = (
#         Application
#         .builder()
#         .token(TELEGRAM_BOT_TOKEN)
#         .build()
#     )


#     app.add_handler(
#         CommandHandler(
#             "start",
#             start
#         )
#     )


#     app.add_handler(
#         MessageHandler(
#             filters.TEXT
#             & ~filters.COMMAND,
#             echo
#         )
#     )


#     print(
#         "Telegram bot çalışıyor..."
#     )

#     print(
#         "Durdurmak için CTRL + C"
#     )


#     app.run_polling()


# if __name__ == "__main__":
#     main()



# import asyncio
# import os
# import random

# from dotenv import load_dotenv

# from telegram import Update

# from telegram.ext import (
#     Application,
#     CommandHandler,
#     ContextTypes
# )

# from weather_service import (
#     get_weather,
#     WeatherError
# )


# load_dotenv()


# TELEGRAM_BOT_TOKEN = os.getenv(
#     "TELEGRAM_BOT_TOKEN"
# )


# # ============================================================
# # FUNNY WEATHER COMMENT
# # ============================================================

# def get_funny_comment(weather):

#     temperature = weather["temperature"]

#     description = weather["description"].lower()


#     # Önce hava olaylarına bakalım

#     if "yağmur" in description:

#         comments = [
#             "Şemsiyeyi unutma, sonra sokakta ücretsiz duş alma ☔😂",
#             "Gökyüzü bugün muslukları açık bırakmış aga ☔",
#             "Yağmur var. Saçı yaptıysan geçmiş olsun 😄"
#         ]

#         return random.choice(comments)


#     if "kar" in description:

#         comments = [
#             "Kar var aga. Penguen görürsen selam söyle 🐧😂",
#             "Dışarısı buzdolabının premium paketi olmuş ❄️",
#             "Kar geliyor. Yaz lastiğiyle artistlik yapma 😄"
#         ]

#         return random.choice(comments)


#     # Sonra sıcaklığa bakalım

#     if temperature >= 35:

#         comments = [
#             "Dışarısı fırın ayarında. Güneş mesaiye fazla kalmış ☀️😂",
#             "Aga dışarı çıkmadan önce erime garantisini kontrol et 🔥",
#             "Bu hava değil, airfryer testi olmuş 😭🔥"
#         ]


#     elif temperature >= 28:

#         comments = [
#             "Hava baya 'klimayı açsam mı?' seviyesinde 😄",
#             "Güneş görevini biraz fazla ciddiye almış ☀️",
#             "Soğuk içeceklerin değer kazandığı saatler 😎"
#         ]


#     elif temperature >= 20:

#         comments = [
#             "Hava mis. Eve kapanmak için bahanen kalmadı 😎",
#             "Tam gezmelik hava, bilgisayara yapışıp kalma 😂",
#             "Hava senden daha kararlı bugün 😄"
#         ]


#     elif temperature >= 10:

#         comments = [
#             "Bir üstüne bir şey al aga, artistliğin zamanı değil 😄",
#             "Serinlik var. Montla kavga etmeye gerek yok ama hazırlıklı ol.",
#             "Hava hafif tripli, tedbirli çık 😎"
#         ]


#     else:

#         comments = [
#             "Dışarısı buzdolabı demo sürümü olmuş 🥶",
#             "Aga hava soğuk. Burnun senden önce eve dönmesin 😂",
#             "Montu giy. Moda sonra, hayatta kalmak önce 🥶"
#         ]


#     return random.choice(comments)


# # ============================================================
# # MESSAGE FORMATTER
# # ============================================================

# def format_weather_message(weather):

#     funny_comment = get_funny_comment(
#         weather
#     )


#     message = (
#         f"🌦️ {weather['city']}, "
#         f"{weather['country']}\n\n"

#         f"🌡️ Sıcaklık: "
#         f"{weather['temperature']:.1f} °C\n"

#         f"🤔 Hissedilen: "
#         f"{weather['feels_like']:.1f} °C\n"

#         f"💧 Nem: "
#         f"%{weather['humidity']}\n"

#         f"🌬️ Rüzgar: "
#         f"{weather['wind_kmh']:.1f} km/h\n"

#         f"☁️ Bulutluluk: "
#         f"%{weather['clouds']}\n"

#         f"🔵 Basınç: "
#         f"{weather['pressure']} hPa\n"

#         f"👁️ Görüş: "
#         f"{weather['visibility_km']:.1f} km\n"

#         f"🌤️ Durum: "
#         f"{weather['description'].capitalize()}\n\n"

#         f"💬 {funny_comment}"
#     )


#     return message


# # ============================================================
# # /START COMMAND
# # ============================================================

# async def start(
#     update: Update,
#     context: ContextTypes.DEFAULT_TYPE
# ):

#     message = (
#         "Aga hoş geldin 😎🌦️\n\n"

#         "Ben senin hava durumu elemanınım.\n"
#         "Meteoroloji diploması yok ama API sağlam 😂\n\n"

#         "Şimdilik şöyle kullan:\n\n"

#         "/hava İzmir\n"
#         "/hava Muğla\n"
#         "/hava Antalya\n\n"

#         "Şehri söyle, gerisini bana bırak."
#     )


#     await update.message.reply_text(
#         message
#     )


# # ============================================================
# # /HAVA COMMAND
# # ============================================================

# async def hava(
#     update: Update,
#     context: ContextTypes.DEFAULT_TYPE
# ):

#     # Kullanıcı şehir yazmamışsa

#     if not context.args:

#         await update.message.reply_text(
#             "Aga şehir nerede? 😂\n\n"
#             "Mesela:\n"
#             "/hava İzmir"
#         )

#         return


#     city = " ".join(
#         context.args
#     )


#     loading_message = (
#         await update.message.reply_text(
#             f"🔎 {city} için gökyüzünü sorguluyorum...\n"
#             "Bulutları sayıyorum, iki dakika 😄"
#         )
#     )


#     try:

#         # requests senkron çalıştığı için
#         # ayrı thread'de çalıştırıyoruz.
#         weather = await asyncio.to_thread(
#             get_weather,
#             city
#         )


#         message = format_weather_message(
#             weather
#         )


#         await loading_message.edit_text(
#             message
#         )


#     except WeatherError as error:

#         await loading_message.edit_text(
#             f"❌ {error}"
#         )


#     except Exception as error:

#         print(
#             "Beklenmeyen hata:",
#             error
#         )


#         await loading_message.edit_text(
#             "Aga sistem bir yerde ayağını kabloya taktı 😂\n"
#             "Birazdan tekrar dene."
#         )


# # ============================================================
# # MAIN
# # ============================================================

# def main():

#     if not TELEGRAM_BOT_TOKEN:

#         print(
#             "❌ TELEGRAM_BOT_TOKEN bulunamadı."
#         )

#         return


#     app = (
#         Application
#         .builder()
#         .token(
#             TELEGRAM_BOT_TOKEN
#         )
#         .build()
#     )


#     app.add_handler(
#         CommandHandler(
#             "start",
#             start
#         )
#     )


#     app.add_handler(
#         CommandHandler(
#             "hava",
#             hava
#         )
#     )


#     print()
#     print(
#         "🤖 Weather Bot çalışıyor..."
#     )

#     print(
#         "🌦️ Hava durumu sistemi hazır."
#     )

#     print(
#         "🛑 Durdurmak için CTRL + C"
#     )

#     print()


#     app.run_polling()


# if __name__ == "__main__":
#     main()





import asyncio
import os
import random

from dotenv import load_dotenv

from telegram import Update

from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

from weather_service import (
    get_weather,
    WeatherError
)


load_dotenv()


TELEGRAM_BOT_TOKEN = os.getenv(
    "TELEGRAM_BOT_TOKEN"
)


# ============================================================
# TÜRKİYE ŞEHİRLERİ
# ============================================================

TURKISH_CITIES = [
    "Adana",
    "Adıyaman",
    "Afyonkarahisar",
    "Ağrı",
    "Amasya",
    "Ankara",
    "Antalya",
    "Artvin",
    "Aydın",
    "Balıkesir",
    "Bilecik",
    "Bingöl",
    "Bitlis",
    "Bolu",
    "Burdur",
    "Bursa",
    "Çanakkale",
    "Çankırı",
    "Çorum",
    "Denizli",
    "Diyarbakır",
    "Edirne",
    "Elazığ",
    "Erzincan",
    "Erzurum",
    "Eskişehir",
    "Gaziantep",
    "Giresun",
    "Gümüşhane",
    "Hakkari",
    "Hatay",
    "Isparta",
    "Mersin",
    "İstanbul",
    "İzmir",
    "Kars",
    "Kastamonu",
    "Kayseri",
    "Kırklareli",
    "Kırşehir",
    "Kocaeli",
    "Konya",
    "Kütahya",
    "Malatya",
    "Manisa",
    "Kahramanmaraş",
    "Mardin",
    "Muğla",
    "Muş",
    "Nevşehir",
    "Niğde",
    "Ordu",
    "Rize",
    "Sakarya",
    "Samsun",
    "Siirt",
    "Sinop",
    "Sivas",
    "Tekirdağ",
    "Tokat",
    "Trabzon",
    "Tunceli",
    "Şanlıurfa",
    "Uşak",
    "Van",
    "Yozgat",
    "Zonguldak",
    "Aksaray",
    "Bayburt",
    "Karaman",
    "Kırıkkale",
    "Batman",
    "Şırnak",
    "Bartın",
    "Ardahan",
    "Iğdır",
    "Yalova",
    "Karabük",
    "Kilis",
    "Osmaniye",
    "Düzce"
]


# ============================================================
# TEXT NORMALIZATION
# ============================================================

def normalize_text(text):

    text = text.lower()

    # Büyük İ -> küçük i dönüşümünde oluşabilen
    # unicode problemini temizliyoruz.
    text = text.replace(
        "i̇",
        "i"
    )

    return text


# ============================================================
# CITY DETECTION
# ============================================================

def find_city_in_text(message):

    normalized_message = normalize_text(
        message
    )


    for city in TURKISH_CITIES:

        normalized_city = normalize_text(
            city
        )

        if normalized_city in normalized_message:

            return city


    return None


# ============================================================
# FUNNY WEATHER COMMENT
# ============================================================

def get_funny_comment(weather):

    temperature = weather["temperature"]

    description = weather[
        "description"
    ].lower()

    humidity = weather["humidity"]

    wind = weather["wind_kmh"]


    # YAĞMUR
    if "yağmur" in description:

        comments = [
            "Şemsiyeyi unutma aga, sokakta ücretsiz duş paketi var ☔😂",

            "Gökyüzü bugün musluğu açık bırakmış ☔",

            "Saçı yaptıysan geçmiş olsun, doğa başka plan yapmış 😂"
        ]

        return random.choice(
            comments
        )


    # KAR
    if "kar" in description:

        comments = [
            "Kar var aga. Penguen görürsen selam söyle 🐧😂",

            "Dışarısı buzdolabının premium sürümü olmuş ❄️",

            "Kar yağıyor. Yaz lastiğiyle Fast & Furious çekme 😂"
        ]

        return random.choice(
            comments
        )


    # ÇOK SICAK
    if temperature >= 35:

        comments = [
            "Aga dışarısı hava değil, airfryer olmuş 🔥😂",

            "Güneş bugün kişisel mesele yapmış olayı ☀️😭",

            "Dışarı çıkacaksan SPF değil kaynakçı maskesi lazım neredeyse 😂"
        ]


    # SICAK
    elif temperature >= 28:

        comments = [
            "Klimayla duygusal bağ kurmalık hava 😄",

            "Soğuk içecek hisseleri bugün yükselişte 📈😂",

            "Güneş mesaiyi fazla ciddiye almış ☀️"
        ]


    # GÜZEL HAVA
    elif temperature >= 20:

        comments = [
            "Hava mis aga. Eve kapanırsan sorumluluk sende 😎",

            "Tam dışarı çıkmalık hava, bilgisayar senden bir süre ayrı kalabilir 😂",

            "Bu hava yürüyüş diye bağırıyor resmen 😄"
        ]


    # SERİN
    elif temperature >= 10:

        comments = [
            "Üstüne bir şey al aga, artistliğe gerek yok 😄",

            "Hava hafif tripli. Montu yakınlarda tut 😂",

            "Ne sıcak ne soğuk... hava karar verememiş."
        ]


    # SOĞUK
    else:

        comments = [
            "Montu giy aga. Moda sonra, hayatta kalmak önce 🥶😂",

            "Dışarısı buzdolabı demo sürümü olmuş.",

            "Burnun senden önce eve dönmesin, baya soğuk 😂"
        ]


    # Ekstra durumlar
    if humidity >= 85:

        comments.append(
            "Nem de sağlam; saçların kendi bağımsızlığını ilan edebilir 😂"
        )


    if wind >= 40:

        comments.append(
            "Rüzgar sağlam aga, 60 kiloysan virajlarda dikkat 🌬️😂"
        )


    return random.choice(
        comments
    )


# ============================================================
# WEATHER MESSAGE
# ============================================================

def format_weather_message(weather):

    comment = get_funny_comment(
        weather
    )


    return (
        f"🌦️ {weather['city']}, "
        f"{weather['country']}\n\n"

        f"🌡️ Sıcaklık: "
        f"{weather['temperature']:.1f} °C\n"

        f"🤔 Hissedilen: "
        f"{weather['feels_like']:.1f} °C\n"

        f"💧 Nem: "
        f"%{weather['humidity']}\n"

        f"🌬️ Rüzgar: "
        f"{weather['wind_kmh']:.1f} km/h\n"

        f"☁️ Bulutluluk: "
        f"%{weather['clouds']}\n"

        f"🔵 Basınç: "
        f"{weather['pressure']} hPa\n"

        f"👁️ Görüş: "
        f"{weather['visibility_km']:.1f} km\n"

        f"🌤️ Durum: "
        f"{weather['description'].capitalize()}\n\n"

        f"💬 {comment}"
    )


# ============================================================
# WEATHER RESPONSE
# ============================================================

async def send_weather(
    update,
    city
):

    loading_messages = [
        f"🔎 {city} için gökyüzüne bakıyorum aga...",

        f"🌍 {city} uydularına bağlanıyorum... NASA telefonu açarsa haber veririm 😂",

        f"☁️ {city} bulutlarını sayıyorum... Biraz kalabalık olabilir 😄",

        f"📡 {city} hava verilerini çekiyorum... Meteoroloji departmanı göreve başladı."
    ]


    loading_message = (
        await update.message.reply_text(
            random.choice(
                loading_messages
            )
        )
    )


    try:

        weather = await asyncio.to_thread(
            get_weather,
            city
        )


        message = format_weather_message(
            weather
        )


        await loading_message.edit_text(
            message
        )


    except WeatherError as error:

        await loading_message.edit_text(
            f"❌ {error}"
        )


    except Exception as error:

        print(
            "Beklenmeyen hata:",
            error
        )


        await loading_message.edit_text(
            "Aga sistem kabloya ayağını taktı 😂\n"
            "Biraz sonra tekrar dene."
        )


# ============================================================
# /START
# ============================================================

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    messages = [
        (
            "Aga hoş geldin 😎🌦️\n\n"

            "Ben hava durumuna bakan elemanım.\n"
            "Meteoroloji diploması yok ama API sağlam 😂\n\n"

            "Bana direkt şöyle yazabilirsin:\n\n"

            "👉 İzmir'de hava nasıl?\n"
            "👉 Muğla kaç derece?\n"
            "👉 Antalya'da yanıyor muyuz?\n"
            "👉 İstanbul hava durumu\n\n"

            "İstersen klasik yöntem de var:\n"
            "/hava İzmir"
        ),

        (
            "Selam aga 👋😂\n\n"

            "Gökyüzü departmanı göreve hazır.\n\n"

            "Şehir söyle yeter:\n"
            "\"Muğla'da hava nasıl?\"\n\n"

            "Ben gerisini hallederim 🌦️"
        )
    ]


    await update.message.reply_text(
        random.choice(
            messages
        )
    )


# ============================================================
# /HAVA
# ============================================================

async def hava(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    if not context.args:

        await update.message.reply_text(
            "Aga şehri söylemeyi unuttun 😂\n\n"
            "Örnek:\n"
            "/hava İzmir"
        )

        return


    city = " ".join(
        context.args
    )


    await send_weather(
        update,
        city
    )


# ============================================================
# NORMAL TEXT MESSAGE
# ============================================================

async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    message = update.message.text


    city = find_city_in_text(
        message
    )


    # Şehir bulundu
    if city:

        await send_weather(
            update,
            city
        )

        return


    # Şehir bulunamadı
    responses = [
        (
            "Aga şehir göremedim mesajda 😂\n\n"
            "Mesela:\n"
            "\"İzmir'de hava nasıl?\""
        ),

        (
            "Ben hava botuyum aga, falcı değilim 😂\n"
            "Bir şehir söyle de bakalım."
        ),

        (
            "Şehir eksik patron 😄\n\n"
            "\"Muğla kaç derece?\"\n"
            "gibi bir şey yaz."
        ),

        (
            "Gökyüzüne bakarım da hangi gökyüzüne bakacağımı söylemedin 😂🌦️"
        )
    ]


    await update.message.reply_text(
        random.choice(
            responses
        )
    )


# ============================================================
# MAIN
# ============================================================

def main():

    if not TELEGRAM_BOT_TOKEN:

        print(
            "❌ TELEGRAM_BOT_TOKEN bulunamadı."
        )

        return


    app = (
        Application
        .builder()
        .token(
            TELEGRAM_BOT_TOKEN
        )
        .build()
    )


    # /start
    app.add_handler(
        CommandHandler(
            "start",
            start
        )
    )


    # /hava İzmir
    app.add_handler(
        CommandHandler(
            "hava",
            hava
        )
    )


    # Normal mesaj
    app.add_handler(
        MessageHandler(
            filters.TEXT
            & ~filters.COMMAND,
            handle_message
        )
    )


    print()
    print(
        "🤖 Weather Bot çalışıyor..."
    )

    print(
        "🧠 Doğal mesaj algılama aktif."
    )

    print(
        "🌦️ 81 Türkiye ili tanınıyor."
    )

    print(
        "🛑 CTRL + C ile kapat."
    )

    print()


    app.run_polling()


if __name__ == "__main__":
    main()