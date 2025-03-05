from django.urls import path

from .views import MyOrderView, CreateOrdenProductoView

urlpatterns = [
    path("", MyOrderView.as_view(), name="orden"),
    path("agregar_producto", CreateOrdenProductoView.as_view(), name="agregar_producto"),

]