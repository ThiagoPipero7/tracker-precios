# Tracker de Precios

Aplicación en Python que sigue el precio de productos de Mercado Libre,
guarda el historial en una base de datos, muestra la evolución en un panel web y avisa por Telegram cuando un precio baja.

![Panel del tracker](capturas/grafico.png)

## Qué hace

- Permite cargar productos desde un panel web.
- Revisa los precios automáticamente cada cierto tiempo y guarda el historial en SQLite.
- Compara cada precio nuevo con el último guardado y detecta bajas.
- Envía un aviso por Telegram cuando un precio baja.
- Muestra un panel con la lista de productos y, por cada uno, el precio actual, el mínimo, el máximo y un gráfico del historial.

## Tecnologías

- Python
- SQLite
- Flask (panel web) y Chart.js (gráficos)
- API de Telegram (requests)
- python-dotenv

## Estado del proyecto

- **Funciona:** base de datos, detección de bajas, avisos por Telegram,
  revisión automática, panel web con gráfico y formulario para agregar productos.
- **En desarrollo:** la consulta real de precios a la API de Mercado Libre. Hoy el tracker usa precios simulados, y la aplicación está en proceso de aprobación en Mercado Libre.

## Estructura

- `db.py`: funciones de la base de datos (productos, precios, detección de bajas).
- `tracker.py`: bucle que revisa los precios cada cierto tiempo.
- `notificador.py`: envío de mensajes por Telegram.
- `precios.py`: obtención del token de la API de Mercado Libre.
- `app.py`: panel web (Flask).
- `templates/` y `static/`: plantillas HTML y estilos.

## Cómo correrlo

1. Clonar el repositorio, crear un entorno virtual e instalar las dependencias:

   pip install requests python-dotenv flask

2. Crear un archivo `.env` con tus credenciales de Telegram:

   TELEGRAM_TOKEN=tu_token
   TELEGRAM_CHAT_ID=tu_chat_id

3. Crear la base de datos:

   python db.py

4. Iniciar el panel web (en una terminal):

   python app.py

   y abrir http://127.0.0.1:5000

5. Iniciar el tracker (en otra terminal):

   python tracker.py