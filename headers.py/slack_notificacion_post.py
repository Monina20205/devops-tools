# Tu Misión del Día: "La Notificación de Slack (Simulada)"
# Vamos a simular que tu script terminó una tarea y debe avisar a un canal de chat (Slack o Discord funcionan igual).

# Instrucciones:

# Crea notificacion.py.

# La URL destino será: "https://httpbin.org/post" (Simularemos que es la API de Slack).

# Slack suele pedir un JSON con el formato: {"text": "Mensaje aquí"}.

# Crea un diccionario con un mensaje: "⚠️ Alerta: El servidor de Producción tiene CPU al 99%".

# Envía el POST.

# Imprime la respuesta del servidor para verificar que recibió tu mensaje de texto correctamente.

# ¡A enviar datos! Pega tu código cuando lo tengas.

import requests

url = "https://httpbin.org/post"

slack_v = {
    "text": "⚠️ Alerta: El servidor de Producción tiene CPU al 99%"
}

print("📤 Enviando orden al servidor...")

r = requests.post(url, json=slack_v)
print(r)

if r.status_code == 200:
    print("✅ El servidor recibió esto:")
    # httpbin nos devuelve lo que le enviamos para confirmar
    respuesta_servidor = r.json()
    print(respuesta_servidor['json'])
else:
    print("❌ Error al enviar")
