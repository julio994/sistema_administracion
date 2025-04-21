from django.urls import path
from .views import abrir_caja, detalle_caja, cerrar_caja, lista_cajas

urlpatterns = [
    path('abrir/', abrir_caja, name='abrir_caja'),
    path('<int:caja_id>/', detalle_caja, name='detalle_caja'),
    

    path('<int:caja_id>/cerrar/', cerrar_caja, name='cerrar_caja'),
    path('lista/', lista_cajas, name='lista_cajas'),
]