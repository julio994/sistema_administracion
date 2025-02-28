from django.contrib import admin
from django.urls import path
from .views import ProductoFormView

urlpatterns = [
    path('crear/', ProductoFormView.as_view(), name="crear_producto"),
]
