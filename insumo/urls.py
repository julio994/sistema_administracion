from django.contrib import admin
from django.urls import path
from .views import InsumoFormView, InsumoListView


urlpatterns = [
    path('', InsumoListView.as_view(), name="lista_insumo"),
    path('crear/', InsumoFormView.as_view(), name="crear_insumo"),
    
]