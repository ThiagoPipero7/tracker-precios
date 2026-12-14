# Importamos la librería que nos permite hacer pedidos a internet
import requests

# Dirección de la API de búsqueda de Mercado Libre (MLA = Argentina)
url = "https://api.mercadolibre.com/sites/MLA/search"

# Hacemos el pedido (GET) a esa dirección.
# En "params" va lo que queremos buscar: requests arma solo el "?q=..." de la URL
respuesta = requests.get(url, params={"q": "teclado mecanico"})

# Mostramos el código de estado: 200 = todo bien, 403 = sin permiso, 404 = no existe
print(respuesta.status_code)