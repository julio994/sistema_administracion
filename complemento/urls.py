from django.urls import path
from .views import crear_complemento, lista_complementos

urlpatterns = [
    path('', lista_complementos, name='listar_complementos'),
    path('crear/', crear_complemento, name='crear_complemento'),
]