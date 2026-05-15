"""Descarga Bootstrap (CSS + JS Bundle) desde CDN y lo guarda en static/vendor/bootstrap.
Uso:
    python static/download_bootstrap.py
"""
import os
import urllib.request

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VENDOR_DIR = os.path.join(BASE_DIR, 'static', 'vendor', 'bootstrap')

FILES = {
    'css/bootstrap.min.css': 'https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css',
    'js/bootstrap.bundle.min.js': 'https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js',
}


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def download():
    for rel_path, url in FILES.items():
        dest_path = os.path.join(VENDOR_DIR, rel_path)
        ensure_dir(os.path.dirname(dest_path))
        print(f'Downloading {url} -> {dest_path}')
        try:
            urllib.request.urlretrieve(url, dest_path)
        except Exception as e:
            print('Error al descargar:', e)


if __name__ == '__main__':
    ensure_dir(VENDOR_DIR)
    download()
