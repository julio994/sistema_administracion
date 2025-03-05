from django.contrib import admin
from django.urls import path
from .views import MedidaFormView, MedidaListView


urlpatterns = [
    path('', MedidaListView.as_view(), name="lista_medidas"),
    path('crear/', MedidaFormView.as_view(), name="crear_medida"),
    ]