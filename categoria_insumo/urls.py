from django.urls import path
from .views import categoria_insumo, crear_categoria  # funciones reales

urlpatterns = [
    path('', categoria_insumo, name='categoria_insumo_list'),
    path('crear/', crear_categoria, name='crear_categoria_insumo'),
]