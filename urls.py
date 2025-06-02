
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('producto/', include('producto.urls')),
    path('', include('users.urls')),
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


] 
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



