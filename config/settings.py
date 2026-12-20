"""
Configuración principal del proyecto Django `visitor_management`.

Aquí se define cómo se comporta la aplicación mientras trabajas en local:
rutas, base de datos, plantillas, seguridad de contraseñas, idioma, hora y
archivos estáticos. Está pensada para desarrollo, así que antes de subir algo
a producción hay que sacar `SECRET_KEY` a variables de entorno y revisar
`DEBUG` y `ALLOWED_HOSTS`.
"""

# Utilidad estándar de Python para armar rutas de carpetas sin depender del sistema operativo.
from pathlib import Path

# Carpeta raíz del proyecto (`visitor_management/`), subiendo dos niveles desde `config/settings.py`.
BASE_DIR = Path(__file__).resolve().parent.parent


# Ajustes rápidos para desarrollo local (no usar tal cual en producción).

# Clave con la que Django firma sesiones y datos sensibles; cámbiala por una variable de entorno al desplegar.
SECRET_KEY = 'django-insecure--l_o80hw96_7=j!0e&o0*7@i$c1ifas@)74%*3!a4@^b462s7r'

# Muestra el detalle de los errores en pantalla mientras desarrollas; ponlo en `False` en producción.
DEBUG = True

# Nombres o IPs permitidos para responder peticiones; vacío en local (Django acepta localhost/127.0.0.1).
ALLOWED_HOSTS = []


# Aplicaciones encendidas dentro del proyecto.

INSTALLED_APPS = [
    'django.contrib.admin',  # Panel de administración en `/admin/`.
    'django.contrib.auth',  # Usuarios, grupos, contraseñas y permisos.
    'django.contrib.contenttypes',  # Registro interno de modelos que usan `auth` y `admin`.
    'django.contrib.sessions',  # Guarda datos de sesión entre visitas del usuario.
    'django.contrib.messages',  # Mensajes rápidos de aviso o error (por ejemplo, al guardar algo).
    'django.contrib.staticfiles',  # Ubica y sirve CSS, JS e imágenes.
    'visitor.apps.VisitorConfig',  # App de control de visitantes `visitors/`.
]

# Capas intermedias por donde pasan todas las peticiones y respuestas, en este orden.
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',  # Refuerzos básicos de seguridad HTTP.
    'django.contrib.sessions.middleware.SessionMiddleware',  # Lee y guarda la sesión de cada visita.
    'django.middleware.common.CommonMiddleware',  # Limpieza básica de URLs (como barras finales).
    'django.middleware.csrf.CsrfViewMiddleware',  # Protege los formularios POST contra falsificaciones.
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # Asocia el usuario actual a `request.user`.
    'django.contrib.messages.middleware.MessageMiddleware',  # Habilita los mensajes temporales.
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # Evita que metan tu sitio dentro de un `<iframe>`.
]

# Archivo donde arranca el mapa de URLs del proyecto.
ROOT_URLCONF = 'config.urls'

# Configuración del motor que arma las páginas HTML con datos de Django.
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',  # Motor oficial de plantillas de Django.
        'DIRS': [],  # Carpetas extra de plantillas compartidas (vacío por ahora).
        'APP_DIRS': True,  # Permite buscar plantillas dentro de `templates/` en cada app.
        'OPTIONS': {
            # Datos que se inyectan solos en las plantillas.
            'context_processors': [
                'django.template.context_processors.request',  # Pasa `request` a las plantillas.
                'django.contrib.auth.context_processors.auth',  # Pasa `user` y `perms` a las plantillas.
                'django.contrib.messages.context_processors.messages',  # Pasa los mensajes flash a las plantillas.
            ],
        },
    },
]

# Punto de entrada WSGI para servidores tradicionales de Python.
WSGI_APPLICATION = 'config.wsgi.application'


# Base de datos.

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # SQLite, cómodo para empezar sin montar otro servidor.
        'NAME': BASE_DIR / 'db.sqlite3',  # Archivo local donde vivirán las tablas.
    }
}


# Reglas para que las contraseñas de usuarios no sean tan débiles.

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',  # Evita claves muy parecidas al nombre o correo.
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',  # Exige un mínimo de caracteres.
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',  # Bloquea contraseñas típicas o filtradas.
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',  # Rechaza claves hechas solo con números.
    },
]


# Idioma y zona horaria.

LANGUAGE_CODE = 'es-ve'  # Español de Venezuela para textos y formatos locales.

TIME_ZONE = 'America/Caracas'  # Hora local de Caracas.

USE_I18N = True  # Activa el sistema de traducción de Django.

USE_TZ = True  # Guarda horas en UTC internamente y las convierte a Caracas al mostrarlas.


# Archivos estáticos (CSS, JavaScript e imágenes).

STATIC_URL = 'static/'  # Prefijo de URL con el que se piden los archivos estáticos.
STATIC_ROOT = BASE_DIR / 'static'  # Carpeta donde `collectstatic` reunirá los archivos al desplegar.

# Tipo de ID automático por defecto para las tablas de tus modelos.
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'