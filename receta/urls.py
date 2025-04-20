from django.urls import path
from . import views

urlpatterns = [
   path('', views.listar_recetas, name='receta_list'),
    path('nueva/', views.crear_receta, name='crear_receta'),
    path('detalle/', views.listar_receta_detalles, name='detalle_receta'),
    
]