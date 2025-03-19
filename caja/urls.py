from django.urls import path
from .views import abrir_caja, detalle_caja, cerrar_caja

urlpatterns = [
    path("abrir/", abrir_caja, name="abrir_caja"),
    path("detalle/<int:caja_id>/", detalle_caja, name="detalle_caja"),
    path("cerrar/<int:caja_id>/", cerrar_caja, name="cerrar_caja"),


]