from establecimiento.models import Establecimiento

def establecimiento_actual(request):
    establecimiento_id = request.session.get("establecimiento_id")
    if establecimiento_id:
        try:
            establecimiento = Establecimiento.objects.get(id=establecimiento_id)
            return {"establecimiento": establecimiento}
        except Establecimiento.DoesNotExist:
            pass
    return {"establecimiento": None}
