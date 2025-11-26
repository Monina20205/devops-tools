import requests

url = "https://httpbin.org/headers"

# 1. Petición SIN disfraz (Como lo hacíamos antes)
print("--- Petición Normal ---")
r = requests.get(url)
print(r.json()['headers']['User-Agent']) 
# Verás algo como "python-requests/2.31.0" (¡Nos descubrieron!)

# 2. Petición CON disfraz (Headers)
print("\n--- Petición con Headers ---")

mis_headers = {
    "User-Agent": "MiNavegadorSuperSeguro/1.0",
    "Authorization": "Bearer TOKEN-SECRET-123" # Simulando una clave
}

r = requests.get(url, headers=mis_headers)
datos = r.json()

print(f"User-Agent detectado: {datos['headers']['User-Agent']}")
print(f"Token recibido: {datos['headers']['Authorization']}")