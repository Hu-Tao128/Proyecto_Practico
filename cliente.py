import json

import requests


BASE_URL = "http://127.0.0.1:8000/api"


def imprimir_respuesta(nombre, response):
    print(f"\n{nombre}")
    print(f"Status: {response.status_code}")
    try:
        print(json.dumps(response.json(), indent=2, ensure_ascii=False))
    except ValueError:
        print(response.text)


def obtener_peliculas():
    response = requests.get(f"{BASE_URL}/peliculas/", timeout=10)
    imprimir_respuesta("GET /peliculas/", response)


def crear_pelicula():
    payload = {
        "titulo": "Ejemplo de pelicula",
        "sinopsis": "Película creada desde cliente.py",
        "anio_estreno": 2024,
        "duracion_minutos": 110,
        "genero": 1,
        "director": 1,
    }
    response = requests.post(f"{BASE_URL}/peliculas/", json=payload, timeout=10)
    imprimir_respuesta("POST /peliculas/", response)


if __name__ == "__main__":
    obtener_peliculas()
    crear_pelicula()
