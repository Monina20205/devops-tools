import requests

url = "https://httpbin.org/post"

# Los datos que queremos enviar (El Payload)
mi_payload = {
    "usuario": "moninaavina",
    "accion": "borrar_base_datos", # 😈
    "confirmado": True
}

print("📤 Enviando orden al servidor...")

# Fíjate que usamos 'json=' en lugar de 'params='
# Esto convierte tu diccionario a JSON automáticamente y lo mete en el Body
respuesta = requests.post(url, json=mi_payload)

if respuesta.status_code == 200:
    print("✅ El servidor recibió esto:")
    # httpbin nos devuelve lo que le enviamos para confirmar
    respuesta_servidor = respuesta.json()
    print(respuesta_servidor['json'])
else:
    print("❌ Error al enviar")