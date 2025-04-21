from .models import Caja

def caja_abierta_context(request):
    caja_abierta = Caja.objects.filter(abierta=True).first()
    return {
        'caja_abierta_id': caja_abierta.id if caja_abierta else None
    }
