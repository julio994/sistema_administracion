from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.db.models import Sum
from .models import Caja, CajaBase
from compra.models import Compra
from pedido.models import Pedido

from .forms import AbrirCajaForm, CerrarCajaForm, CajaBaseFormSet

def abrir_caja(request):
    """ Vista para abrir una caja ingresando las bases de los medios de pago. """
    if request.method == 'POST':
        form = AbrirCajaForm(request.POST)
        formset = CajaBaseFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            caja = form.save()
            bases = formset.save(commit=False)
            for base in bases:
                base.caja = caja
                base.save()
            return redirect('detalle_caja', caja_id=caja.id)
    else:
        form = AbrirCajaForm()
        formset = CajaBaseFormSet()

    return render(request, 'caja/abrir_caja.html', {'form': form, 'formset': formset})



def detalle_caja(request, caja_id):
    """Vista para ver los datos de la caja antes de cerrarla."""
    caja = get_object_or_404(Caja, id=caja_id)
    bases = CajaBase.objects.filter(caja=caja)

    # Sumar todas las bases de la caja
    total_bases = bases.aggregate(total=Sum('base'))['total'] or 0

    # Obtener la suma de compras por cada medio de pago
    compras_por_medio = Compra.objects.filter(fecha__gte=caja.fecha_apertura).values('medio_pago__nombre').annotate(total=Sum('total'))
    total_compras = sum(item.get('total', 0) for item in compras_por_medio)

    # Obtener la suma de pedidos por cada medio de pago (Corrección aquí)
    pedidos_por_medio = Pedido.objects.filter(order_date__gte=caja.fecha_apertura).values('medio_pago__nombre').annotate(total=Sum('sub_total'))
    total_pedidos = sum(item.get('total', 0) for item in pedidos_por_medio)

    # Calcular total general
    total_general = total_bases + total_pedidos - total_compras

    # Guardar solo si cambia
    if caja.total_general != total_general:
        caja.total_general = total_general
        caja.save()

    return render(request, 'caja/detalle_caja.html', {
        'caja': caja,
        'bases': bases,
        'compras_por_medio': compras_por_medio,
        'pedidos_por_medio': pedidos_por_medio
    })  
def cerrar_caja(request, caja_id):
    """ Vista para cerrar la caja y guardar los datos definitivos. """
    caja = get_object_or_404(Caja, id=caja_id)
    bases = CajaBase.objects.filter(caja=caja)

    compras_por_medio = Compra.objects.filter(fecha__gte=caja.fecha_apertura).values('medio_pago__nombre').annotate(total=Sum('total'))
    pedidos_por_medio = Pedido.objects.filter(order_date__gte=caja.fecha_apertura).values('medio_pago__nombre').annotate(total=Sum('sub_total'))

    if request.method == 'POST':
        form = CerrarCajaForm(request.POST, instance=caja)
        if form.is_valid():
            caja.cerrar_caja()
            return redirect('lista_cajas')
    else:
        form = CerrarCajaForm(instance=caja)

    return render(request, 'caja/cerrar_caja.html', {
        'form': form,
        'caja': caja,
        'bases': bases,
        'compras_por_medio': compras_por_medio,
        'pedidos_por_medio': pedidos_por_medio
    })

def lista_cajas(request):
    """ Vista para listar todas las cajas creadas. """
    cajas = Caja.objects.all().order_by('-fecha_apertura')
    return render(request, 'caja/lista_cajas.html', {'cajas': cajas})
