# urls.py
from django.urls import path
from .views import crear_articulo, lista_articulos

urlpatterns = [
    path("crear/", crear_articulo, name="crear_articulo"),
    path("", lista_articulos, name="lista_articulos"),
]