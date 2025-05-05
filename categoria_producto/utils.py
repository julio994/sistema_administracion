# categoria_producto/utils.py

from django.http import Http404

def obtener_establecimiento_desde_sesion(request):
    # Implementación de la función
    establecimiento = request.session.get('establecimiento')
    if not establecimiento:
        raise Http404("Establecimiento no encontrado")
    return establecimiento
