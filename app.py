from flask import Flask, render_template, abort, request, redirect, url_for
from db import (
    obtener_productos,
    buscar_producto_id,
    obtener_ultimo_precio,
    ver_historial,
    obtener_nombre,
    agregar_producto,   # NUEVO: la función que ya escribimos para insertar productos
)
app = Flask(__name__)


def formatear_precio(precio):
    # Si todavía no hay precios guardados, mostramos un guion
    if precio is None:
        return "-"

    # 45000.0 -> "$45.000" (puntos como separador de miles, estilo argentino)
    return "$" + f"{precio:,.0f}".replace(",", ".")


@app.route("/")
def inicio():
    productos = []

    # Armamos una lista con los datos de cada producto
    for nombre, item_id in obtener_productos():
        producto_id = buscar_producto_id(item_id)
        precio = obtener_ultimo_precio(producto_id)

        # Cada producto es un diccionario; en la plantilla usamos p.nombre, p.precio...
        productos.append({
            "id": producto_id,  # NUEVO: lo necesitamos para armar el link a la página del producto
            "nombre": nombre,
            "item_id": item_id,
            "precio": formatear_precio(precio),
        })

    # Le pasamos la lista a la plantilla con el nombre "productos"
    return render_template("index.html", productos=productos)


# Página de cada producto. <int:producto_id> toma el número de la dirección
@app.route("/producto/<int:producto_id>")
def producto(producto_id):
    nombre = obtener_nombre(producto_id)

    # Si el id no existe, mostramos el error 404 estándar ("no encontrado")
    if nombre is None:
        abort(404)

    # ver_historial devuelve una lista de tuplas: [(precio, fecha), ...]
    historial = ver_historial(producto_id)

    # Separamos en dos listas, que es lo que necesita el gráfico
    precios = [precio for precio, fecha in historial]
    fechas = [fecha for precio, fecha in historial]

    # NUEVO: calculamos el resumen. Si todavía no hay precios, mostramos guiones
    if precios:
        actual = formatear_precio(precios[-1])   # el último de la lista es el más reciente
        minimo = formatear_precio(min(precios))  # min() devuelve el valor más chico
        maximo = formatear_precio(max(precios))  # max() devuelve el más grande
    else:
        actual = minimo = maximo = "-"

    # CAMBIO: ahora también le pasamos a la plantilla actual, minimo y maximo
    return render_template(
        "producto.html",
        nombre=nombre,
        precios=precios,
        fechas=fechas,
        actual=actual,
        minimo=minimo,
        maximo=maximo,
    )

# methods: esta dirección acepta GET (ver el formulario) y POST (enviarlo)
@app.route("/agregar", methods=["GET", "POST"])
def agregar():
    # Si el usuario apretó "Guardar", el navegador manda un POST
    if request.method == "POST":
        # Leemos lo escrito en los campos. strip() borra espacios de más al principio y al final
        nombre = request.form["nombre"].strip()
        item_id = request.form["item_id"].strip().upper()  # upper() lo pasa a mayúsculas

        # Solo guardamos si los dos campos tienen algo escrito
        if nombre and item_id:
            agregar_producto(nombre, item_id)
            # Volvemos a la lista de productos
            return redirect(url_for("inicio"))

        # Si faltó algún dato, mostramos el formulario de nuevo con un aviso
        return render_template("agregar.html", error="Completá los dos campos.")

    # Si es un GET, mostramos el formulario vacío
    return render_template("agregar.html", error=None)


if __name__ == "__main__":
    app.run(debug=True)