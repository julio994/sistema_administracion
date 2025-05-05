from django.urls import path
from . import views
from .views import PedidoListView

urlpatterns = [
    path('', PedidoListView.as_view(), name='lista_pedidos'),
    path('<int:pk>/', views.detalle_pedido, name='detalle_pedido'),
    path('crear/', views.CrearPedidoView.as_view(), name='crear_pedido'),
    path("total_medio_pago/", views.TotalPorMedioPagoView.as_view(), name="total_medio_pago"),
    path('categoria/<int:categoria_id>/articulos/', views.articulos_por_categoria, name='articulos_por_categoria'),
    path('activos/', views.pedidos_activos, name='pedidos_activos'),
    path('pedidos/editar/<int:pk>/', views.editar_pedido, name='editar_pedido'),
]