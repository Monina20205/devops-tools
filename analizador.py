import os

error_count = 0

print("Abriendo archivo server logs en mode lectura")
print("-" * 60)
try:
    with open("server.log", "r") as f:
        
        for linea in f:
            if "[ERROR]" in linea:
                error_count += 1
                print(f"Econtrado: {linea.strip()}")
    
    print("-" * 60)
    print(f"🚨 Se encontraron {error_count} errores en el file")
   
except FileNotFoundError:
    print("❌ Error: No encontré el archivo 'server.log'. Créalo primero.")