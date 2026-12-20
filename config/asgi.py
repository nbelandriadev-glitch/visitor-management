"""
Configuración ASGI para el proyecto `config`.

Expone el punto de entrada asíncrono (`application`) que usan servidores como
Uvicorn o Daphne para hablar con Django (útil si más adelante sumas WebSockets,
notificaciones en tiempo real o tareas asíncronas).
"""

# Para leer o definir variables de entorno del sistema.
import os

# Fabrica la aplicación ASGI de Django a partir de tu configuración.
from django.core.asgi import get_asgi_application

# Indica qué archivo de ajustes debe cargar si no se especificó otro afuera.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Objeto que el servidor ASGI importa y ejecuta para atender peticiones.
application = get_asgi_application()