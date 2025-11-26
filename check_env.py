import os

entorno = os.getenv("ENTORNO")
if entorno == "PROD":
    print("🛑 CUIDADO: Estás en Producción. Acceso de solo lectura.")
elif entorno == "DEV":
    print("✅ Modo Desarrollo. Tienes permisos totales.")
else:
    print("⚠️ Error: No definiste el entorno.")

