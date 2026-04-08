import requests
import time
import telegram

TOKEN = "8673927839:AAE75x9t058El8Jku2rtO_aiS5r-HeyLx3g"
CHAT_ID = "1474005270"

URLS = [
    "https://www.ticketmaster.com.mx/bts-world-tour-arirang-in-mexico-ciudad-de-mexico-07-05-2026/event/1400642AA32C84D3?language=en-mx",
    "https://www.ticketmaster.com.mx/bts-world-tour-arirang-in-mexico-ciudad-de-mexico-09-05-2026/event/1400642AA32C84D5?language=en-mx",
    "https://www.ticketmaster.com.mx/bts-world-tour-arirang-in-mexico-ciudad-de-mexico-10-05-2026/event/1400642AA32C84D6?language=en-mx"
]

bot = telegram.Bot(token=TOKEN)

# Ahora guarda estado por cada URL
avisados = {url: False for url in URLS}

def revisar():
    headers = {"User-Agent": "Mozilla/5.0"}

    for url in URLS:
        try:
            r = requests.get(url, headers=headers, timeout=10)
            texto = r.text.lower()

            print(f"Revisando {url[:50]}...")

            if any(palabra in texto for palabra in ["buy", "available", "tickets", "boletos"]):
                if not avisados[url]:
                    bot.send_message(
                        chat_id=CHAT_ID,
                        text=f"🚨 ¡BOLETOS DISPONIBLES! 🚨\n{url}"
                    )
                    avisados[url] = True
                    print("¡Alerta enviada!")
            else:
                avisados[url] = False

        except Exception as e:
            print(f"Error con {url}: {e}")

while True:
    print("Revisando todo...")
    revisar()
    time.sleep(60)
