from django.urls import path

from .views import OrdenListView , CreateOrdenProductoView, CreateOrdenView

urlpatterns = [
    path('', OrdenListView.as_view(), name='lista_ordenes'),
    path("agregar_producto", CreateOrdenProductoView.as_view(), name="agregar_producto"),
    path("crear/", CreateOrdenView.as_view(), name="crear_orden"),
]