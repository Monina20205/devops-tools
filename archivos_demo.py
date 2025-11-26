# 1. Escribir (Crear el archivo)
contenido = "Servidor: nginx-01\nEstado: Activo\n"

print("📝 Creando archivo de reporte...")
with open("reporte.txt", "w") as f:
    f.write(contenido)

# 2. Añadir (Append)
print("➕ Agregando una línea más...")
with open("reporte.txt", "a") as f:
    f.write("Incidencias: 0\n")

# 3. Leer (Read)
print("📖 Leyendo el archivo completo:")
with open("reporte.txt", "r") as f:
    texto = f.read()
    print(texto)