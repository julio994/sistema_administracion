from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.contrib import messages
from django.db.models import Sum
from .models import Caja, CajaBase
from compra.models import Compra
from pedido.models import Pedido
from medio.models import Medio
import logging

logger = logging.getLogger(__name__)


from .forms import AbrirCajaForm, CerrarCajaForm, CajaBaseFormSet


def abrir_caja(request):
    """ Vista para abrir una caja ingresando la base del medio de pago efectivo. """
    if request.method == 'POST':
        form = AbrirCajaForm(request.POST)
        formset = CajaBaseFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            # Verificar si ya existe una caja abierta
            caja_abierta_existente = Caja.objects.filter(abierta=True).first()
            if caja_abierta_existente:
                messages.warning(request, f"Ya existe una caja abierta con ID: {caja_abierta_existente.id}. Cierre la caja actual antes de abrir una nueva.")
                return redirect('detalle_caja', caja_id=caja_abierta_existente.id)
            else:
                caja = form.save(commit=False)
                caja.abierta = True  # ✅ Línea insertada para establecer abierta en True
                caja.save()
                bases = formset.save(commit=False)
                for base in bases:
                    base.caja = caja
                    base.save()

                # Asigna base cero a los demás medios de pago
                otros_medios = Medio.objects.exclude(nombre='efectivo')
                for medio in otros_medios:
                    CajaBase.objects.create(caja=caja, medio_pago=medio, base=0)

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
    suma_total_compras_por_medio = sum(item.get('total', 0) for item in compras_por_medio)

    # Obtener la suma de pedidos por cada medio de pago
    pedidos_por_medio = Pedido.objects.filter(order_date__gte=caja.fecha_apertura).values('medio_pago__nombre').annotate(total=Sum('sub_total'))
    suma_total_pedidos_por_medio = sum(item.get('total', 0) for item in pedidos_por_medio)

    # Calcular totales
    total_compras = suma_total_compras_por_medio
    total_pedidos = suma_total_pedidos_por_medio
    total_general = total_bases + total_pedidos - total_compras

    # Actualizar los valores en la base de datos si han cambiado
    if (
        caja.total_compras != total_compras or
        caja.total_pedidos != total_pedidos or
        caja.total_general != total_general or
        caja.suma_total_compras_por_medio != suma_total_compras_por_medio or
        caja.suma_total_pedidos_por_medio != suma_total_pedidos_por_medio
    ):
        caja.total_compras = total_compras
        caja.total_pedidos = total_pedidos
        caja.total_general = total_general
        caja.suma_total_compras_por_medio = suma_total_compras_por_medio
        caja.suma_total_pedidos_por_medio = suma_total_pedidos_por_medio
        caja.save()

    return render(request, 'caja/detalle_caja.html', {
        'caja': caja,
        'bases': bases,
        'compras_por_medio': compras_por_medio,
        'pedidos_por_medio': pedidos_por_medio,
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


