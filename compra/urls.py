from django.urls import path
from .views import CompraView,  TotalComprasPorMedioView, editar_compra, EliminarCompraView
from . import views 



urlpatterns = [
    path("", CompraView.as_view(), name="compra"),
    path('crear/', views.crear_compra, name='crear_compra'),
    path('total_compras/', TotalComprasPorMedioView.as_view(), name='total_compras_por_medio'),
    path('obtener_medida/<int:insumo_id>/', views.obtener_medida, name='obtener_medida'),
     path('editar/<int:pk>/', editar_compra, name='editar_compra'),
    path('eliminar/<int:pk>/', EliminarCompraView.as_view(), name='eliminar_compra'),
]