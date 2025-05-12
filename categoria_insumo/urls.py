from django.urls import path
from .views import categoria_insumo, crear_categoria, editar_categoria, eliminar_categoria

urlpatterns = [
    path('', categoria_insumo, name='categoria_insumo_list'),
    path('crear/', crear_categoria, name='crear_categoria_insumo'),
    path('editar/<int:pk>/', editar_categoria, name='editar_categoria'),
    path('eliminar/<int:pk>/', eliminar_categoria, name='eliminar_categoria'),

]