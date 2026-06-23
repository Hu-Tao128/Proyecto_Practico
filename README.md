# Catalogo de Peliculas API

API REST desarrollada con Django y Django REST Framework para gestionar peliculas, generos, directores, actores y la relacion entre peliculas y actores.

## Diagrama de modelos

La imagen del diagrama incluida en este proyecto es:

![Diagrama de modelos](diagrama_er.png)

## Tecnologias usadas

- Django
- Django REST Framework
- PostgreSQL
- Docker Compose
- `drf-yasg`
- `django-filter`
- `django-cors-headers`

## Estructura del proyecto

```text
Proyecto_Practico/
├── config/
├── peliculas/
├── cliente.py
├── docker-compose.yml
├── manage.py
├── README.md
├── requirements.txt
└── diagrama_er.png.png
```

## Preparacion del entorno

Crear y activar entorno virtual en Linux:

```bash
python -m venv venv
source venv/bin/activate
```

En Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Levantar la base de datos con Docker

El proyecto usa PostgreSQL definido en `docker-compose.yml`.

Levantar la base:

```bash
docker compose up -d
```

Verificar contenedor:

```bash
docker ps
```

La configuracion usada por Django es:

- Base de datos: `peliculas`
- Usuario: `postgres`
- Password: `postgres`
- Host: `localhost`
- Puerto: `5432`

## Ejecutar la aplicacion

Aplicar migraciones:

```bash
python manage.py migrate
```

Crear superusuario:

```bash
python manage.py createsuperuser
```

Levantar servidor de desarrollo:

```bash
python manage.py runserver
```

## Documentacion Swagger

La documentacion interactiva de la API queda disponible en:

- `http://127.0.0.1:8000/swagger/`
- `http://127.0.0.1:8000/redoc/`

## Filtros y consultas

Ejemplos de filtrado con `django-filter`:

```text
/api/peliculas/?genero=1
/api/peliculas/?anio_estreno=2014
/api/peliculas/?director=1
```

## Cliente de prueba

El archivo `cliente.py` usa `requests` para hacer:

- Un `GET` a `/api/peliculas/`
- Un `POST` a `/api/peliculas/`

Ejecutarlo:

```bash
python cliente.py
```

Antes de usarlo, asegúrate de tener el servidor Django levantado y de haber creado al menos un genero y un director.
