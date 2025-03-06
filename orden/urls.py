from django.urls import path

from .views import MyOrderView, CreateOrdenProductoView, CreateOrdenView

urlpatterns = [
    path("", MyOrderView.as_view(), name="orden"),
    path("agregar_producto", CreateOrdenProductoView.as_view(), name="agregar_producto"),
    path("crear/", CreateOrdenView.as_view(), name="crear_orden"),
]