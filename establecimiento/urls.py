from django.urls import path
from . import views

urlpatterns = [
    path('nuevo/', views.crear_establecimiento, name='crear_establecimiento'),
    path('', views.lista_establecimientos, name='lista_establecimientos'),
    path('editar/<str:pk>/', views.editar_establecimiento, name='editar_establecimiento'),
]