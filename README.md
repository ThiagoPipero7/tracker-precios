# Tracker de Precios

Programa en Python que sigue el precio de productos de Mercado Libre,
guarda el historial en una base de datos y avisa por Telegram cuando un precio baja.

## Qué hace

- Guarda productos y el historial de sus precios en SQLite.
- Compara cada precio nuevo con el último guardado y detecta bajas.
- Envía un aviso a Telegram cuando baja un precio.
- Revisa los precios automáticamente cada cierto tiempo.

## Tecnologías

- Python
- SQLite
- API de Telegram (requests)
- python-dotenv

## Estado del proyecto

- Funciona: base de datos, detección de bajas, avisos por Telegram y revisión automática.
- En desarrollo: la consulta real de precios a la API de Mercado Libre
  (por ahora se usan precios simulados) y un panel web con gráfico de historial.

## Cómo correrlo

1. Clonar el repositorio e instalar las dependencias:

   pip install requests python-dotenv

2. Crear un archivo `.env` con tus credenciales:

   TELEGRAM_TOKEN=tu_token
   TELEGRAM_CHAT_ID=tu_chat_id

3. Crear la base y cargar un producto de prueba:

   python db.py

4. Iniciar el tracker:

   python tracker.py