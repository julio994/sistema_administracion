from django.urls import path
from .views import CompraView,  CreateCompraView,  GetMedidaInsumoView, TotalComprasPorMedioView



urlpatterns = [
    path("", CompraView.as_view(), name="compra"),
    path('crear/', CreateCompraView.as_view(), name='crear_compra'),
    path('get_medida_insumo/<int:insumo_id>/', GetMedidaInsumoView.as_view(), name='get_medida_insumo'),
    path('total_compras/', TotalComprasPorMedioView.as_view(), name='total_compras_por_medio'),
]