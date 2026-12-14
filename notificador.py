import os
import requests
from dotenv import load_dotenv

# Cargamos los valores del archivo .env
load_dotenv()

# Leemos las dos credenciales; ninguna queda escrita en el código
TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def enviar_mensaje(texto):
    # sendMessage es el método de Telegram para mandar un mensaje
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    # Los datos que mandamos: a quién y qué
    datos = {"chat_id": CHAT_ID, "text": texto}

    # POST: le enviamos datos a Telegram para que mande el mensaje
    respuesta = requests.post(url, data=datos)

    # 200 significa que Telegram aceptó el mensaje
    return respuesta.status_code == 200


# Esto se ejecuta solo si corrés este archivo directamente
if __name__ == "__main__":
    if enviar_mensaje("Hola, soy tu tracker de precios"):
        print("Mensaje enviado")
    else:
        print("No se pudo enviar")