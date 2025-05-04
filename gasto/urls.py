from django.urls import path
from . import views

urlpatterns = [
    path('categorias/', views.listar_categorias_gasto, name='lista_categorias_gasto'),
    path('categorias/crear/', views.crear_categoria_gasto, name='crear_categoria_gasto'),
    path('', views.listar_gastos, name='lista_gastos'),
    path('crear/', views.crear_gasto, name='crear_gasto'),
]