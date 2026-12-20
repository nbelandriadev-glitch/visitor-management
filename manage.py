#!/usr/bin/env python3
"""
Script de consola para administrar este proyecto Django.

Es el puente que usas desde la terminal (por ejemplo con `python manage.py check`,
`migrate` o `runserver`) para avisarle a Django qué archivo de configuración
cargar y ejecutar comandos sin tener que escribir rutas largas.
"""

# Permite leer o fijar variables de entorno del sistema.
import os

# Da acceso a los argumentos que escribiste en la terminal (`sys.argv`).
import sys


def main():
    """Prepara el entorno y ejecuta el comando de Django pedido en consola."""
    # Si aún no está definida, le dice a Django que use `config/settings.py`.
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        # Carga el despachador de comandos administrativos de Django.
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Si falla la importación, explica el fallo típico: entorno sin activar o Django no instalado.
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    # Corre exactamente el subcomando y las opciones que pasaste en la terminal.
    execute_from_command_line(sys.argv)


# Evita que el script dispare comandos si otro archivo lo importa por accidente.
if __name__ == '__main__':
    main()