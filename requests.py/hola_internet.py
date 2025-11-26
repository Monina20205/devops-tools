import requests

print("📡 Conectando a GitHub...")

# Hacemos la petición
respuesta = requests.get("https://api.github.com")

# 1. El Código de Estado (Status Code)
# 200 = OK (Todo bien)
# 404 = No encontrado
# 500 = Error del servidor (Fuego en la cocina)
print(f"Código de estado: {respuesta.status_code}")

# 2. El Contenido (JSON)
if respuesta.status_code == 200:
    datos = respuesta.json() # Convertimos la respuesta a Diccionario
    print(f"URL de la API: {datos['current_user_url']}")
else:
    print("❌ Algo salió mal")