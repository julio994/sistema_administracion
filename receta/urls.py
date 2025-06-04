from django.urls import path
from . import views

urlpatterns = [
   path('', views.listar_recetas, name='receta_list'),
    path('nueva/', views.crear_receta, name='crear_receta'),
    path('receta/detalle/<int:pk>/', views.detalle_receta, name='detalle_receta'),

    
]