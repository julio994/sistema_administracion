from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.contrib import messages
from django.db.models import Sum
from .models import Caja, CajaBase
from compra.models import Compra
from pedido.models import Pedido
from medio.models import Medio
from gasto.models import Gasto
from decimal import Decimal
from establecimiento.mixins import obtener_establecimiento_desde_sesion
from insumo.models import Insumo  # Importa el modelo Insumo
from estacion.models import Estacion  # Importa el modelo Estacion


import logging

logger = logging.getLogger(__name__)


from .forms import AbrirCajaForm, CerrarCajaForm, CajaBaseFormSet

def abrir_caja(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)  # 👈 Añadido

    if request.method == 'POST':
        form = AbrirCajaForm(request.POST)
        formset = CajaBaseFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            # Verificar si ya existe una caja abierta para ese establecimiento
            caja_abierta_existente = Caja.objects.filter(abierta=True).first()
            if caja_abierta_existente:
                messages.warning(request, f"Ya existe una caja abierta con ID: {caja_abierta_existente.id}. Cierre la caja actual antes de abrir una nueva.")
                return redirect('detalle_caja', caja_id=caja_abierta_existente.id)
            else:
                caja = form.save(commit=False)
                caja.abierta = True
                # Aquí podrías relacionar la caja con el establecimiento si tienes ese campo
                # caja.establecimiento = establecimiento
                caja.save()
                bases = formset.save(commit=False)
                for base in bases:
                    base.caja = caja
                    base.save()

                otros_medios = Medio.objects.exclude(nombre='efectivo')
                for medio in otros_medios:
                    CajaBase.objects.create(caja=caja, medio_pago=medio, base=0)

                return redirect('detalle_caja', caja_id=caja.id)
    else:
        form = AbrirCajaForm()
        formset = CajaBaseFormSet()

    return render(request, 'caja/abrir_caja.html', {'form': form, 'formset': formset})


def detalle_caja(request, caja_id):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    caja = get_object_or_404(Caja, id=caja_id)
    medios = Medio.objects.all()
    bases = CajaBase.objects.filter(caja=caja)
    compras = Compra.objects.filter(fecha__gte=caja.fecha_apertura)
    pedidos = Pedido.objects.filter(order_date__gte=caja.fecha_apertura)
    gastos = Gasto.objects.filter(fecha__gte=caja.fecha_apertura)
    total_bases = bases.aggregate(total=Sum('base'))['total'] or Decimal(0)
    compras_por_medio = compras.values('medio_pago__nombre').annotate(total=Sum('total'))
    suma_total_compras_por_medio = sum(item.get('total', 0) for item in compras_por_medio)
    pedidos_por_medio = pedidos.values('medio_pago__nombre').annotate(total=Sum('sub_total'))
    suma_total_pedidos_por_medio = sum(item.get('total', 0) for item in pedidos_por_medio)
    gastos_por_medio = gastos.values('medio_pago__nombre').annotate(total=Sum('valor'))
    suma_total_gastos_por_medio = sum(item.get('total', 0) for item in gastos_por_medio)
    total_compras = suma_total_compras_por_medio
    total_pedidos = suma_total_pedidos_por_medio
    total_gastos = suma_total_gastos_por_medio
    total_general = total_bases + total_pedidos - total_compras - total_gastos
    resumen = []
    for medio in medios:
        base_obj = bases.filter(medio_pago=medio).first()
        base = base_obj.base if base_obj else Decimal(0)
        total_compras_medio = compras.filter(medio_pago=medio).aggregate(total=Sum('total'))['total'] or Decimal(0)
        total_pedidos_medio = pedidos.filter(medio_pago=medio).aggregate(total=Sum('sub_total'))['total'] or Decimal(0)
        total_gastos_medio = gastos.filter(medio_pago=medio).aggregate(total=Sum('valor'))['total'] or Decimal(0)
        total_medio = base + total_pedidos_medio -( total_compras_medio + total_gastos_medio)
        resumen.append({
            'medio': medio.nombre,
            'base': base,
            'total_compras': total_compras_medio,
            'total_pedidos': total_pedidos_medio,
            'total_gastos': total_gastos_medio,
            'total_medio': total_medio
        })

    if (
        caja.total_compras != total_compras or
        caja.total_pedidos != total_pedidos or
        caja.total_gastos != total_gastos or
        caja.total_general != total_general
    ):
        caja.total_compras = total_compras
        caja.total_pedidos = total_pedidos
        caja.total_gastos = total_gastos
        caja.total_general = total_general
        caja.save()

    # Lógica para obtener los insumos (similar a InsumoListView)
    estacion_id = request.GET.get('estacion_insumo')  # Puedes usar un parámetro diferente para evitar conflictos
    queryset_insumos = Insumo.objects.filter(establecimiento=establecimiento)
    if estacion_id:
        queryset_insumos = queryset_insumos.filter(estacion_id=estacion_id)
    insumos = queryset_insumos.order_by('categoria_insumo__name')

    insumos_por_categoria = {}
    for insumo in insumos:
        categoria = insumo.categoria_insumo.name
        if categoria not in insumos_por_categoria:
            insumos_por_categoria[categoria] = []
        insumos_por_categoria[categoria].append(insumo)

    estaciones_insumo = Estacion.objects.all()
    estacion_actual_id_insumo = int(estacion_id) if estacion_id else None

    return render(request, 'caja/detalle_caja.html', {
        'caja': caja,
        'bases': bases,
        'compras_por_medio': compras_por_medio,
        'pedidos_por_medio': pedidos_por_medio,
        'gastos_por_medio': gastos_por_medio,
        'resumen': resumen,
        'suma_total_gastos_por_medio': suma_total_gastos_por_medio,
        'total_general': total_general,
        'insumos_por_categoria': insumos_por_categoria,  # Pasa los datos de insumos
        'estaciones_insumo': estaciones_insumo,
        'estacion_actual_id_insumo': estacion_actual_id_insumo,
    })

from django.db.models import Sum

from django.db.models import Sum
from django.shortcuts import render, get_object_or_404, redirect
from .models import Caja, CajaBase, Compra, Pedido, Gasto
from .forms import CerrarCajaForm

def cerrar_caja(request, caja_id):
    caja = get_object_or_404(Caja, id=caja_id)
    bases = CajaBase.objects.filter(caja=caja)

    compras_por_medio = Compra.objects.filter(fecha__gte=caja.fecha_apertura).values('medio_pago__nombre').annotate(total=Sum('total'))
    pedidos_por_medio = Pedido.objects.filter(order_date__gte=caja.fecha_apertura).values('medio_pago__nombre').annotate(total=Sum('sub_total'))

    total_compras = Compra.objects.filter(fecha__gte=caja.fecha_apertura).aggregate(total=Sum('total'))['total'] or 0
    total_pedidos = Pedido.objects.filter(order_date__gte=caja.fecha_apertura).aggregate(total=Sum('sub_total'))['total'] or 0

    # Cálculo por medio de pago para el resumen detallado
    totales_medio_pago = []

    for base in bases:
        medio = base.medio_pago
        total_pedidos_medio = Pedido.objects.filter(order_date__gte=caja.fecha_apertura, medio_pago=medio).aggregate(total=Sum('sub_total'))['total'] or 0
        total_compras_medio = Compra.objects.filter(fecha__gte=caja.fecha_apertura, medio_pago=medio).aggregate(total=Sum('total'))['total'] or 0
        total_gastos_medio = Gasto.objects.filter(fecha__gte=caja.fecha_apertura, medio_pago=medio).aggregate(total=Sum('valor'))['total'] or 0

        total_medio = base.base + total_pedidos_medio + total_compras_medio - total_gastos_medio

        totales_medio_pago.append({
            'medio': medio,
            'base': base.base,
            'total_pedidos': total_pedidos_medio,
            'total_compras': total_compras_medio,
            'total_gastos': total_gastos_medio,
            'total_medio': total_medio
        })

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
    'pedidos_por_medio': pedidos_por_medio,
    'totales_medio_pago': totales_medio_pago
})


def lista_cajas(request):
    """ Vista para listar todas las cajas creadas. """
    cajas = Caja.objects.all().order_by('-fecha_apertura')
    return render(request, 'caja/lista_cajas.html', {'cajas': cajas})


