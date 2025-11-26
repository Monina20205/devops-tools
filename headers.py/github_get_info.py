# Instrucciones:

# Crea un archivo github_info.py.

# Define una variable usuario (puedes usar el mío: "torvalds" - el creador de Linux, o "microsoft").

# La URL es: f"https://api.github.com/users/{usuario}".

# Crea un diccionario de headers: {"User-Agent": "EstudianteDevOps"}.

# Haz la petición GET pasando los headers.

# Si el status es 200:

# Convierte la respuesta a JSON.

# Busca la clave "public_repos" y "name".

# Imprime: "El usuario {nombre} tiene {cantidad} repositorios públicos."

# ¡Inténtalo! Aquí estás combinando APIs, JSON y Headers en un solo script útil.


import requests
import sys 

usuario = "monina20205" 

url = f"https://api.github.com/users/{usuario}"

print("\n--- Petición con Headers ---")


mis_headers = {
    "User-Agent": "EstudianteDevOps"
    }

try:
    r = requests.get(url, headers=mis_headers)
    # print(r)
    data = r.json()
    # print(data)
    if r.status_code == 200:
        print(f"El status code is: {r.status_code}, Ahora busquemos las claves")

        nombre_real = data.get("name", "Sin nombre")
        # followers_number = data.get["followers"]
        repos = data["public_repos"]
        bio = data.get("bio", "Sin biografía")

        print("\n--- INFORME ---")
        print(f"👤 Nombre: {nombre_real}")
        # print(f"👤 Login {followers_number}")
        print(f"📦 Repositorios Públicos: {repos}")
        print(f"📝 Bio: {bio}")
        sys.exit(0)


        # for clave in data:
        #     print(f"this is the name: {data["login"]} and these are the public repos: {data["public_repos"]}")
        #     sys.exit(0)
    else:
        print("No data found")
except requests.exceptions.ConnectionError:
         print(f"❓ Estado desconocidodel sitio")
except requests.exceptions.MissingSchema:
        print(f"   ❌ ERROR CRÍTICO: A la URL  le falta el http:// o https://")
except requests.exceptions.RequestException as e:
        print(f"   🔥 Error inesperado: {e}")




