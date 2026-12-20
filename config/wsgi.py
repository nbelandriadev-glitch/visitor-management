"""
Configuración WSGI para el proyecto `config`.

Expone el punto de entrada síncrono (`application`) que usan servidores web
clásicos de Python (como Gunicorn o uWSGI) para conectar Django con el
servidor HTTP en despliegues tradicionales.
"""

# Para leer o definir variables de entorno del sistema.
import os

# Construye la aplicación WSGI de Django usando la configuración del proyecto.
from django.core.wsgi import get_wsgi_application

# Indica que se use `config/settings.py` si el entorno aún no fijó otro módulo.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Objeto invocable que el servidor WSGI importa y llama por cada petición.
application = get_wsgi_application()