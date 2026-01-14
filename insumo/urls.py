from django.contrib import admin
from django.urls import path
from .views import (
    InsumoFormView,
    InsumoListView,
    InsumoUpdateView,
    InsumoDeleteView,
    
)

urlpatterns = [
    path('', InsumoListView.as_view(), name="lista_insumo"),
   
    path('crear/', InsumoFormView.as_view(), name="crear_insumo"),
    path('editar/<int:pk>/', InsumoUpdateView.as_view(), name='editar_insumo'),
    path('eliminar/<int:pk>/', InsumoDeleteView.as_view(), name='eliminar_insumo'),
    
]