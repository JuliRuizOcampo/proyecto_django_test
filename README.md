# Proyecto Django Profesional

Plantilla base para un proyecto Django con un tema Bootstrap azul elegante.

## Requisitos

- Python 3.11+ instalado
- Acceso a Internet para descargar Bootstrap la primera vez

## Configuración inicial

Abrir una terminal desde la raíz del proyecto `c:\SPDD\proyecto001` y ejecutar:

```cmd
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install django
```

> Si más adelante agregas otras dependencias, crea `requirements.txt` y usa:
>
> ```cmd
> pip install -r requirements.txt
> ```

## Preparar el proyecto

1. Asegúrate de estar en el entorno virtual:

```cmd
.venv\Scripts\activate
```

2. Ejecuta las migraciones iniciales:

```cmd
python manage.py migrate
```

3. Crea un superusuario para el admin de Django:

```cmd
python manage.py createsuperuser
```

4. Descarga los assets locales de Bootstrap:

```cmd
python static\download_bootstrap.py
```

## Ejecutar el servidor

```cmd
python manage.py runserver
```

Después de esto, abre en el navegador:

- http://127.0.0.1:8000/ — Página principal
- http://127.0.0.1:8000/admin/ — Django admin

## Notas importantes

- La carpeta `templates/` contiene la plantilla principal `index.html` y la plantilla base `base.html`.
- El directorio `static/` incluye el script `static\download_bootstrap.py` para descargar Bootstrap localmente.
- `prj_sesion05_01/settings.py` ya está configurado para usar `templates/` y servir `static/` durante el desarrollo.

## Buenas prácticas

- Mantén el entorno virtual activado mientras trabajas en el proyecto.
- No subas el directorio `.venv` al control de versiones.
- Si agregas nuevas apps, ejecuta `python manage.py makemigrations` y `python manage.py migrate`.
