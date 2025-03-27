from django.urls import path
from . import views 

urlpatterns = [
    path("", views.categoria_insumo, name="categoria_insumo_list"),
    path("crear_categoria/", views.crear_categoria, name='crear_categoria_insumo'),
]