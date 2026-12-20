"""
Mapa principal de URLs para el proyecto `config` (`visitor_management`).

Aquí Django decide a dónde mandar cada ruta que llega desde el navegador:
al panel de administración, a las rutas propias de la app `visitor`, a una
redirección desde la portada o a los archivos estáticos en desarrollo.
"""

# Accede a los valores configurados en `config/settings.py` (como rutas de archivos estáticos).
from django.conf import settings

# Ayudante para servir archivos estáticos de forma local mientras desarrollas.
from django.conf.urls.static import static

# Trae el panel de administración listo que incluye Django.
from django.contrib import admin

# `include` delega subrutas a otra app; `path` define cada dirección del sitio.
from django.urls import include, path

# Vista genérica para redirigir una URL hacia otra sin tener que escribir una vista a mano.
from django.views.generic import RedirectView

urlpatterns = [
    path("admin/", admin.site.urls),  # Abre el panel de control del sitio.
    path(
        "visitor/", include("visitor.urls")
    ),  # Pasa todo lo que empiece por `/visitor/` a la app.
    path(
        "", RedirectView.as_view(url="/visitor/")
    ),  # Si entran a la raíz `/`, los lleva a `/visitor/`.
] + static(
    settings.STATIC_URL, document_root=settings.STATIC_ROOT
)  # Expone CSS/JS/imágenes en local.
