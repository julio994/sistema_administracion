from django.urls import path
from . import views 

urlpatterns = [
    path("", views.categoria_producto, name="categoria_producto_list"),
    path("crear_categoria/", views.crear_categoria, name='crear_categoria_producto'),
    path('editar/<int:pk>/', views.editar_categoria, name='editar_categoria'),
    path('eliminar/<int:pk>/', views.eliminar_categoria, name='eliminar_categoria'),
]