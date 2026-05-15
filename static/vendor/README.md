Bootstrap local vendor
======================

Este directorio se usa para guardar los assets de Bootstrap localmente.

Instrucciones:

1. Desde la raíz del proyecto ejecuta:

```bash
python static/download_bootstrap.py
```

2. Al finalizar, los archivos estarán en `static/vendor/bootstrap/css` y `static/vendor/bootstrap/js`.

3. Inicia el servidor Django:

```bash
python manage.py runserver
```
