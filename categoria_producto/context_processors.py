from .models import Categoria_producto
from .utils import obtener_establecimiento_desde_sesion
 # type: ignore # Si es necesario

def categorias_navbar(request):
    try:
        # Obtener establecimiento desde la sesión
        establecimiento = obtener_establecimiento_desde_sesion(request)
        # Obtener todas las categorías del establecimiento
        categorias = Categoria_producto.objects.filter(establecimiento=establecimiento)
    except:
        categorias = []
    return {"categorias": categorias}
