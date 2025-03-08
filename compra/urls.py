from django.urls import path
from .views import CompraView,  CreateCompraView


urlpatterns = [
    path("", CompraView.as_view(), name="compra"),
     path('crear-compra/', CreateCompraView.as_view(), name='crear_compra'),
]