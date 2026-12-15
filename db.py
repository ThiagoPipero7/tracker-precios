# sqlite3 viene incluido con Python
import sqlite3

# Traemos la función que manda mensajes por Telegram desde notificador.py
from notificador import enviar_mensaje

# datetime nos da la fecha y hora actual
from datetime import datetime

# Nombre del archivo donde se va a guardar la base de datos
NOMBRE_DB = "precios.db"


def crear_tablas():
    # Nos conectamos a la base. Si el archivo no existe, se crea solo
    conexion = sqlite3.connect(NOMBRE_DB)

    # El cursor es el "lápiz" con el que le mandamos órdenes SQL a la base
    cursor = conexion.cursor()

    # Tabla de productos. IF NOT EXISTS evita errores si ya estaba creada
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,  -- número único, se genera solo
            nombre TEXT NOT NULL,                  -- ej: "Teclado mecánico"
            item_id TEXT NOT NULL UNIQUE           -- código del producto en ML
        )
    """)

    # Tabla de precios: una fila por cada consulta que hagamos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS precios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto_id INTEGER NOT NULL,          -- a qué producto pertenece
            precio REAL NOT NULL,                  -- el valor en pesos
            fecha TEXT NOT NULL,                   -- cuándo lo consultamos
            FOREIGN KEY (producto_id) REFERENCES productos (id)
        )
    """)

    # commit guarda los cambios; sin esto no se escribe nada en el archivo
    conexion.commit()

    # Cerramos la conexión cuando terminamos
    conexion.close()


def agregar_producto(nombre, item_id):
    conexion = sqlite3.connect(NOMBRE_DB)
    cursor = conexion.cursor()

    # Los ? son huecos; los valores van en la tupla de al lado, en el mismo orden
    # OR IGNORE: si el item_id ya existe (es UNIQUE), no da error, simplemente no lo repite
    cursor.execute(
        "INSERT OR IGNORE INTO productos (nombre, item_id) VALUES (?, ?)",
        (nombre, item_id),
    )

    conexion.commit()
    conexion.close()


def guardar_precio(producto_id, precio):
    conexion = sqlite3.connect(NOMBRE_DB)
    cursor = conexion.cursor()

    # Guardamos la fecha y hora de este momento, con formato de texto: 2026-12-10 15:30:00
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(
        "INSERT INTO precios (producto_id, precio, fecha) VALUES (?, ?, ?)",
        (producto_id, precio, ahora),
    )

    conexion.commit()
    conexion.close()


def ver_historial(producto_id):
    conexion = sqlite3.connect(NOMBRE_DB)
    cursor = conexion.cursor()

    # SELECT trae filas; ORDER BY fecha las ordena de la más vieja a la más nueva
    cursor.execute(
        "SELECT precio, fecha FROM precios WHERE producto_id = ? ORDER BY fecha",
        (producto_id,),
    )

    # fetchall() devuelve todas las filas como una lista de tuplas: [(precio, fecha), ...]
    filas = cursor.fetchall()

    conexion.close()
    return filas

def buscar_producto_id(item_id):
    conexion = sqlite3.connect(NOMBRE_DB)
    cursor = conexion.cursor()

    # Buscamos el id interno del producto usando su código de Mercado Libre
    cursor.execute(
        "SELECT id FROM productos WHERE item_id = ?",
        (item_id,),
    )

    # fetchone() devuelve una tupla como (1,) o None si no hay coincidencias
    fila = cursor.fetchone()

    conexion.close()

    # Si no encontró nada, devolvemos None
    if fila is None:
        return None

    # Si encontró algo, devolvemos solo el número (la posición 0 de la tupla)
    return fila[0]

def obtener_ultimo_precio(producto_id):
    conexion = sqlite3.connect(NOMBRE_DB)
    cursor = conexion.cursor()

    # ORDER BY fecha DESC ordena de la más nueva a la más vieja
    # LIMIT 1 nos quedamos solo con la primera, o sea, la más reciente
    cursor.execute(
        "SELECT precio FROM precios WHERE producto_id = ? ORDER BY fecha DESC LIMIT 1",
        (producto_id,),
    )

    fila = cursor.fetchone()
    conexion.close()

    # Si el producto todavía no tiene precios guardados, devolvemos None
    if fila is None:
        return None

    return fila[0]


def registrar_precio(item_id, precio_nuevo):
    # Primero verificamos que el producto exista
    producto_id = buscar_producto_id(item_id)
    if producto_id is None:
        print("Ese producto no está registrado:", item_id)
        return False

    # Leemos el último precio ANTES de guardar el nuevo
    precio_anterior = obtener_ultimo_precio(producto_id)

    # Ahora sí guardamos el precio nuevo
    guardar_precio(producto_id, precio_nuevo)

    # Hay baja si ya había un precio anterior y el nuevo es menor
    if precio_anterior is not None and precio_nuevo < precio_anterior:
        # Armamos el texto del aviso con los dos precios
        mensaje = f"¡Bajó el precio! {item_id}: de ${precio_anterior} a ${precio_nuevo}"

        print(mensaje)

        # Además de mostrarlo en la terminal, lo mandamos a Telegram
        enviar_mensaje(mensaje)
        return True

    print("Sin baja de precio")
    return False

def obtener_productos():
    conexion = sqlite3.connect(NOMBRE_DB)
    cursor = conexion.cursor()

    # Traemos el nombre y el código de todos los productos guardados
    cursor.execute("SELECT nombre, item_id FROM productos")

    # Lista de tuplas: [(nombre, item_id), ...]
    productos = cursor.fetchall()

    conexion.close()
    return productos

def obtener_nombre(producto_id):
    conexion = sqlite3.connect(NOMBRE_DB)
    cursor = conexion.cursor()

    # Buscamos solo el nombre del producto que tiene ese id
    cursor.execute("SELECT nombre FROM productos WHERE id = ?", (producto_id,))

    fila = cursor.fetchone()
    conexion.close()

    # Si no existe ese id, devolvemos None
    if fila is None:
        return None

    return fila[0]

if __name__ == "__main__":
    crear_tablas()
    agregar_producto("Teclado mecánico de prueba", "MLA000000001")

    # El último precio guardado era 44000, así que 30000 es una baja
    registrar_precio("MLA000000001", 30000)

    # Este es igual al anterior: no debería mandar nada
    registrar_precio("MLA000000001", 30000)