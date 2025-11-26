# Crea un archivo monitor.py.

# Importa requests.

# Define una lista de URLs. Pon una buena y una mala para probar:

# Python

# sitios = ["https://www.google.com", "https://www.google.com/esta-pagina-no-existe"]
# Usa un bucle for para recorrer cada sitio.

# Dentro del bucle, haz requests.get(sitio).

# Usa if/else con el status_code:

# Si es 200: Imprime "✅ {sitio} está ONLINE".

# Si es 404: Imprime "⚠️ {sitio} no existe (404)".

# Si es cualquier otro: Imprime "❓ Estado desconocido: {codigo}".

# ⚠️ OJO (Tip Pro): Si pones una URL que no existe (ej. http://asdfg-no-existe.com),
#  el script explotará con un error de conexión antes de darte un status code. Para evitar que explote,
#   envuelve la petición en un bloque try/except (como hicimos con los archivos), así:


import os
import requests

sitios = ["https://www.google.com", "https://www.google.com/esta-pagina-no-existe", "localhost", "http://github.com"]

for sitio in sitios:
    try:
         respuesta = requests.get(sitio)
         print(f"The status of the sitio: {sitio} is: {respuesta.status_code}")
         if respuesta.status_code == 200:
            print(f"✅ {sitio} está ONLINE")
         elif respuesta.status_code == 404:
            print(f"⚠️ {sitio} no existe (404)")
    except requests.exceptions.ConnectionError:
         print(f"❓ Estado desconocidodel sitio")
    except requests.exceptions.MissingSchema:
        print(f"   ❌ ERROR CRÍTICO: A la URL '{sitio}' le falta el http:// o https://")
    except requests.exceptions.RequestException as e:
        print(f"   🔥 Error inesperado: {e}")

         

        


   