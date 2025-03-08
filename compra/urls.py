from django.urls import path
from .views import CompraView, CreateCompraInsumoView, CreateCompraView


urlpatterns = [
    path("", CompraView.as_view(), name="compra"),
    path("crear", CreateCompraInsumoView.as_view(), name="comprar_insumo"),
     path('crear-compra/', CreateCompraView.as_view(), name='crear_compra'),
]