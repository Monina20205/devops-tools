import os
import time
import argparse
import logging

# Configuración de Logs
logging.basicConfig(filename='limpieza.log', level=logging.INFO, format='%(asctime)s - %(message)s')

def limpiar_archivos(carpeta, dias):
    # Validar que la carpeta exista (Seguridad básica)
    if not os.path.exists(carpeta):
        print(f"❌ Error: La carpeta '{carpeta}' no existe.")
        return

    # Calculamos el tiempo límite
    ahora = time.time()
    limite_segundos = dias * 86400 

    logging.info(f"--- Iniciando limpieza en: {carpeta} (Mayor a {dias} días) ---")
    print(f"🔎 Analizando {carpeta}...")

    # Contador para saber cuánto borramos
    borrados = 0
    
    # Recorremos la carpeta
    for archivo in os.listdir(carpeta):
        ruta_completa = os.path.join(carpeta, archivo)

        # Solo nos interesan los archivos
        if os.path.isfile(ruta_completa):
            try:
                # 1. Obtener datos
                stat = os.stat(ruta_completa)
                tiempo_archivo = stat.st_mtime
                
                # 2. Calcular edad
                edad = ahora - tiempo_archivo

                # 3. Decidir si borrar
                if edad > limite_segundos:
                    os.remove(ruta_completa)
                    borrados += 1
                    
                    mensaje = f"🗑️ Eliminado: {archivo}"
                    print(mensaje) # Para que lo veas en pantalla
                    logging.info(mensaje) # Para que quede en el registro
            
            except Exception as e:
                print(f"⚠️ No se pudo borrar {archivo}: {e}")
                logging.error(f"Error con {archivo}: {e}")

    # ESTO AHORA ESTÁ FUERA DEL BUCLE (A la altura del 'for', no dentro)
    logging.info(f"--- Limpieza finalizada. Total eliminados: {borrados} ---")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Herramienta de Limpieza de Logs")
    parser.add_argument("--folder", required=True, help="Carpeta a limpiar")
    parser.add_argument("--days", type=int, default=7, help="Días de antigüedad")
    
    args = parser.parse_args()
    
    limpiar_archivos(args.folder, args.days)
    print(f"✅ Proceso terminado. Revisa 'limpieza.log' para detalles.")