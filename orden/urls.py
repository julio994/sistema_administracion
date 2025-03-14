from django.urls import path

from .views import OrdenListView , CreateOrdenProductoView, CreateOrdenView, TotalPorMedioPagoView

urlpatterns = [
    path('', OrdenListView.as_view(), name='lista_ordenes'),
    path("agregar_producto", CreateOrdenProductoView.as_view(), name="agregar_producto"),
    path("crear/", CreateOrdenView.as_view(), name="crear_orden"),
    path("total-por-medio-pago/", TotalPorMedioPagoView.as_view(), name="total_por_medio_pago"),
]