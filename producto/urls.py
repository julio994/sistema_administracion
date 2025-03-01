from django.contrib import admin
from django.urls import path
from .views import ProductoFormView, ProductoListView

urlpatterns = [
    path('', ProductoListView.as_view(), name="lista_productos"),
    path('crear/', ProductoFormView.as_view(), name="crear_producto"),
]
