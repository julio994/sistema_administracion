from django.urls import path
from .views import crear_adicional, lista_adicional

urlpatterns = [
    path('', lista_adicional, name='lista_adicional'),
    path('crear/', crear_adicional, name='crear_adicional'),
]