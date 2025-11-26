import json

# 1. LEER (Read)
print("📖 Leyendo configuración...")
with open("config.json", "r") as f:
    datos = json.load(f) # ¡Magia! Ahora 'datos' es un diccionario

print(f"Versión actual: {datos['version']}")

# 2. MODIFICAR (Update)
print("🔧 Actualizando versión...")
datos["version"] = "2.0.0"
datos["features_habilitadas"].append("modo_oscuro")

# 3. GUARDAR (Write)
print("💾 Guardando cambios...")
with open("config.json", "w") as f:
    # indent=4 hace que el archivo se vea bonito y legible para humanos
    json.dump(datos, f, indent=4) 

print("✅ Hecho.")