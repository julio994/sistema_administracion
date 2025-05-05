from django.http import Http404
from .models import Establecimiento

def obtener_establecimiento_desde_sesion(request):
    estab_id = request.session.get('establecimiento_id')
    if not estab_id:
        raise Http404("Establecimiento no seleccionado")
    
    try:
        return Establecimiento.objects.get(id=estab_id)
    except Establecimiento.DoesNotExist:
        raise Http404("Establecimiento no válido")
    
    return request.session.get('establecimiento')