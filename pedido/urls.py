# pedido/urls.py
from django.urls import path
from . import views
from .views import CreatePedidoView, TotalPorMedioPagoView, articulos_por_categoria, pedidos_activos

urlpatterns = [
    path('', views.lista_pedidos, name='lista_pedidos'),
    path('<int:pk>/', views.detalle_pedido, name='detalle_pedido'),
    path('crear/', CreatePedidoView.as_view(), name='crear_pedido'),
    path("total_medio_pago/", TotalPorMedioPagoView.as_view(), name="total_medio_pago"),
    path('categoria/<int:categoria_id>/articulos/', articulos_por_categoria, name='articulos_por_categoria'),
    path('activos/', pedidos_activos, name='pedidos_activos'),
]
