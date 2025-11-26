import argparse

# 1. Crear el parser (el cerebro que lee la consola)
parser = argparse.ArgumentParser(description="Herramienta de Despliegue v1.0")

# 2. Definir los argumentos esperados
# Argumento obligatorio (sin guiones)
parser.add_argument("servicio", help="Nombre del microservicio a desplegar")

# Argumento opcional (con guiones --)
parser.add_argument("--env", default="dev", help="Entorno destino (dev/prod)")
parser.add_argument("--replicas", type=int, default=1, help="Número de copias")

# 3. Procesar los argumentos
args = parser.parse_args()

# 4. Usar los datos (Ya vienen limpios en 'args')
print(f"🚀 Iniciando despliegue de '{args.servicio}'")
print(f"🌍 Entorno: {args.env}")
print(f"🤖 Replicas: {args.replicas}")

if args.replicas > 5:
    print("⚠️  Advertencia: Son muchas réplicas. ¿Tienes suficiente RAM?")

