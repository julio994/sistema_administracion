from django.contrib import admin
from django.urls import path
from .views import ClienteFormView, ClienteListView


urlpatterns = [
    path('', ClienteListView.as_view(), name="lista_clientes"),
    path('crear/', ClienteFormView.as_view(), name="crear_cliente"),
]
