from django.contrib import admin
from django.urls import path
from .views import ProductoFormView, ProductoListView, ProductoListAPI


urlpatterns = [
    path('', ProductoListView.as_view(), name="lista_productos"),
    path('api/', ProductoListAPI.as_view(), name="lista_productos_api"),
    path('crear/', ProductoFormView.as_view(), name="crear_producto"),
]
