# Paso 2: Crea el script filtro_aws.py:

# Carga el JSON.

# Itera sobre la lista de instancias (está dentro de la clave "instances").

# SI el estado (state) es "running", imprime la IP.

# Resultado esperado:

# 10.0.0.1 10.0.0.5

import os 
import json

print("Loading file....")
print("-" * 60)

with open("aws_instances.json", "r") as f:
    datos = json.load(f)

lista_instancias = datos["instances"]

for maquina in lista_instancias:
    if maquina["state"] == "running":
        print(f"🚀 Instancia activa encontrada: {maquina['ip']}")
  


print("-" * 30)
print("🏁 Búsqueda finalizada.")



