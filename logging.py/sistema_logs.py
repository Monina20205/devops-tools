import logging

# 1. Configuración básica
# filename: Dónde guardar el texto.
# level: A partir de qué gravedad guardar (INFO ignora los DEBUG).
# format: Cómo se verá cada línea (Fecha - Nivel - Mensaje).
logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

print("📺 Esto sale en la pantalla (consola)")

# 2. Escribiendo en el archivo log
logging.info("Iniciando el sistema de respaldos...")
logging.warning("El espacio en disco es bajo (15% libre).")

try:
    resultado = 10 / 0
except ZeroDivisionError:
    # exception() guarda el error Y automáticamente agrega el "Traceback" técnico
    logging.error("Intentaron dividir por cero", exc_info=True)

logging.info("Programa finalizado.")