import subprocess

print("Ejecutando un comando de sistema (ls -l)...")

# subprocess.run toma una LISTA de palabras, no un string largo
# capture_output=True: Guarda lo que sale para que lo uses en variables
# text=True: Te devuelve texto, no bytes raros
resultado = subprocess.run(["ls", "-l"], capture_output=True, text=True)

# Ahora 'resultado' es un objeto con la info de la ejecución
print("El comando terminó con código:", resultado.returncode) # 0 = Éxito

if resultado.returncode == 0:
    print("\n📂 Salida del comando:\n")
    print(resultado.stdout)
else:
    print("❌ Hubo un error:", resultado.stderr)