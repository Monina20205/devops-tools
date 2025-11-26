import os  # Importamos la librería del sistema operativo

# Intentamos leer una variable llamada "DB_PASSWORD"
# El segundo valor "NoEncontrado" es lo que devuelve si la variable no existe (un default)
password = os.getenv("DB_PASSWORD", "NoEncontrada")

print(f"La contraseña secreta es: {password}")