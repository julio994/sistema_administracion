# urls.py
from django.urls import path
from .views import crear_articulo, lista_articulos, productos_por_categoria

urlpatterns = [
    path("crear/", crear_articulo, name="crear_articulo"),
    path("", lista_articulos, name="lista_articulos"),
     path("categoria/<int:categoria_id>/", productos_por_categoria, name="productos_por_categoria"),
]