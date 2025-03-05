from django.urls import path
from .views import CompraView, CreateCompraInsumoView


urlpatterns = [
    path("", CompraView.as_view(), name="comprar"),
    path("crear", CreateCompraInsumoView.as_view(), name="comprar_insumo"),

]