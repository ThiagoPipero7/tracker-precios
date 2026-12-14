import time
import random

# Traemos las funciones que ya hicimos en db.py
from db import registrar_precio, obtener_productos

# Cada cuántos segundos se revisan los precios.
# Para probar usamos 10; en la vida real serían horas (ej: 3 * 60 * 60)
INTERVALO_SEGUNDOS = 10


def obtener_precio(item_id):
    # TEMPORAL: devuelve un precio inventado entre 25000 y 45000.
    # Cuando Mercado Libre apruebe la app, acá va la consulta real a la API.
    return random.randint(25000, 45000)


def revisar_precios():
    # Recorremos todos los productos guardados en la base
    for nombre, item_id in obtener_productos():
        precio = obtener_precio(item_id)
        print(f"{nombre}: ${precio}")

        # Guarda el precio y avisa por Telegram si bajó
        registrar_precio(item_id, precio)


if __name__ == "__main__":
    print("Tracker iniciado. Para detenerlo: Ctrl + C")

    # try/except atrapa el Ctrl + C para que no muestre el error largo
    try:
        while True:
            revisar_precios()
            time.sleep(INTERVALO_SEGUNDOS)
    except KeyboardInterrupt:
        print("\nTracker detenido")