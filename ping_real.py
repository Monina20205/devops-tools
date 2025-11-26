# Hace unos días hicimos un ping "falso" con listas. Hoy harás uno REAL usando tu tarjeta de red.
# Instrucciones:
# Crea un script ping_real.py.

# Define una variable host = "google.com".

# Usa subprocess.run para hacer un ping real a ese host.

# Ojo al comando: En Mac el ping infinito es el default, así que debes limitarlo a 1 paquete.

# Comando lista: ["ping", "-c", "1", host]

# Captura la salida (capture_output=True).

# Verifica el returncode:
# Si es 0: Imprime "✅ {host} está ONLINE".
# Si no es 0: Imprime "❌ {host} está CAÍDO".
# ¡Inténtalo! Verás cómo tu script realmente tarda un segundo en responder porque está viajando por internet.


import subprocess
print("Ejecutando comandos de sistema")
print("-"*60)
#definir una variable 
host = "safari.com"

comando_list = subprocess.run(["ping", "-c", "1", host], capture_output=True)
try:
    if comando_list.returncode == 0:
        print("✅ {host} está ONLINE")
        print("-"*60)
    else:
        print("❌ {host} está CAÍDO")

except HostNotSpecified:
    print("Revisa el formato, es incorrecto!!")
    print("-"*60)


print(f"El comando termino con codigo:{comando_list.returncode}")
print("-"*60)