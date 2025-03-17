# pedido/urls.py
from django.urls import path
from . import views
from .views import CreatePedidoView, TotalPorMedioPagoView

urlpatterns = [
    path('', views.lista_pedidos, name='lista_pedidos'),
    path('<int:pk>/', views.detalle_pedido, name='detalle_pedido'),
    path('crear/', CreatePedidoView.as_view(), name='crear_pedido'),
    path("total_medio_pago/", TotalPorMedioPagoView.as_view(), name="total_medio_pago"),
]
