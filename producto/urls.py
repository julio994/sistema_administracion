from django.urls import path
from .views import ProductoListView, crear_producto

urlpatterns = [
    path('', ProductoListView.as_view(), name='producto_list'),
    path('crear/', crear_producto, name='producto_crear'),
]