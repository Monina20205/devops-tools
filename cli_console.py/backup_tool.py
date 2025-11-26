# Requisitos:

# Debe usar argparse.

# Debe aceptar un argumento obligatorio: carpeta_origen (qué vamos a guardar).

# Debe aceptar un argumento opcional: --comprimir (un "flag" o bandera).

# Pista: Para banderas de sí/no, usa action="store_true" en el add_argument.

# La lógica:

# Imprime: "Leyendo datos de {carpeta_origen}..."

# Si --comprimir fue activado: Imprime "📦 Comprimiendo archivos en ZIP..."

# Si no: Imprime "📂 Copiando archivos sin comprimir..."

# ¡Inténtalo! Cuando lo tengas, prueba ejecutarlo con y sin la bandera --comprimir

import argparse

parser = argparse.ArgumentParser(description="Herramienta de Despliegue v1.0")

parser.add_argument("carpeta_origen", help="Nombre de la carpeta que vamos a guardar")

parser.add_argument("--comprimir", action="store_true")


print("Leyendo datos de {carpeta_origen}...")

args = parser.parse_args()

print(f"📂 Leyendo datos de: {args.carpeta_origen}...")
time.sleep(1) # Simulamos que piensa un poco

if args.comprimir:
    print("📦 Modo compresión activado.")
    print(f"   --> Creando archivo {args.carpeta_origen}.zip ...")
else:
    print("📄 Modo copia simple.")
    print(f"   --> Copiando archivos tal cual a /backup/{args.carpeta_origen} ...")

print("✅ Proceso finalizado.")






