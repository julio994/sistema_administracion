from django.contrib import admin
from django.urls import path
from .views import EstacionFormView, EstacionListView


urlpatterns = [
    path('', EstacionListView.as_view(), name="lista_estaciones"),
    path('crear/', EstacionFormView.as_view(), name="crear_estacion"),
]
