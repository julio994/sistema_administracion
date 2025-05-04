"""
URL configuration for sistema_administracion project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('producto/', include('producto.urls')),
    path('usuarios/', include('users.urls')),
    path("orden/", include("orden.urls")),
    path("estacion/", include("estacion.urls")),
    path("medida/", include("medida.urls")),
    path("compra/", include("compra.urls")),
    path("cliente/", include("cliente.urls")),
    path("medio/", include("medio.urls")),
    path("insumo/", include("insumo.urls")),
    path("complemento/", include("complemento.urls")),
    path("articulo/", include("articulo.urls")),
    path("pedido/", include("pedido.urls")),
    path("caja/", include("caja.urls")),
    path("categoria_insumo/", include("categoria_insumo.urls")),
    path("categoria_producto/", include("categoria_producto.urls")),
    path("receta/", include("receta.urls")),
    path("adicional/", include("adicional.urls")),
    path("gasto/", include("gasto.urls")),
    path('establecimientos/', include('establecimiento.urls')),



] 
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



