from django.shortcuts import render, redirect
from django.shortcuts import render, get_object_or_404
from django.forms import formset_factory
from django.db.models import Sum
from django.views import View
from django.http import HttpResponse
from .models import Caja, CajaDetalle
from .forms import CajaBaseForm, CajaForm, CajaDetalleForm
from django.forms import modelformset_factory
from medio.models import Medio
from compra.models import Compra
from pedido.models import Pedido 
from django.utils.timezone import now


from .forms import CajaForm  # Crearemos un formulario para ingresar la base



def abrir_caja(request):
    if request.method == "POST":
        caja_form = CajaForm(request.POST)
        base_form = CajaBaseForm(request.POST)  # Se crea la instancia con los datos del POST

        if caja_form.is_valid() and base_form.is_valid():
            # Crear la Caja
            caja = caja_form.save()

            # Crear una entrada en CajaDetalle por cada medio de pago con su base respectiva
            for medio in Medio.objects.all():
                base = base_form.cleaned_data.get(f'base_{medio.id}', 0)  # Obtener base
                CajaDetalle.objects.create(caja=caja, medio_pago=medio, base=base)

            return redirect("detalle_caja", caja_id=caja.id)
    else:
        caja_form = CajaForm()
        base_form = CajaBaseForm()

    return render(request, "caja/abrir_caja.html", {"caja_form": caja_form, "base_form": base_form})



def detalle_caja(request, caja_id):
    caja = get_object_or_404(Caja, id=caja_id)
    detalles = CajaDetalle.objects.filter(caja=caja)

    # Obtener el total de compras y pedidos por medio de pago
    compras_por_medio = Compra.objects.values('medio_pago__nombre').annotate(total=Sum('total'))
    pedidos_por_medio = Pedido.objects.values("medio_pago__nombre").annotate(total=Sum("sub_total"))

    resumen_medios_pago = {}

    # Agregar compras al resumen
    for compra in compras_por_medio:
        medio = compra["medio_pago__nombre"]
        resumen_medios_pago[medio] = {
            "compras": compra["total"] or 0,  # Evita None
            "pedidos": 0,
            "total": -(compra["total"] or 0)
        }

    # Agregar pedidos al resumen
    for pedido in pedidos_por_medio:
        medio = pedido["medio_pago__nombre"]
        if medio not in resumen_medios_pago:
            resumen_medios_pago[medio] = {"compras": 0, "pedidos": 0, "total": 0}

        resumen_medios_pago[medio]["pedidos"] = pedido["total"] or 0  # Evita None
        resumen_medios_pago[medio]["total"] = resumen_medios_pago[medio]["pedidos"] - resumen_medios_pago[medio]["compras"]

    return render(request, "caja/detalle_caja.html", {
        "caja": caja,
        "detalles": detalles,
        "resumen_medios_pago": resumen_medios_pago,
        "fecha": caja.fecha,  # Pasar la fecha al template
        "is_active": caja.is_active,  # Pasar el estado de la caja al template
    })
DetalleCajaFormSet = modelformset_factory(CajaDetalle, form=CajaDetalleForm, extra=0)


def cerrar_caja(request, caja_id):
    caja = get_object_or_404(Caja, id=caja_id)
    detalles = CajaDetalle.objects.filter(caja=caja)

    # Obtener compras y pedidos por medio de pago
    compras_por_medio = Compra.objects.values("medio_pago__id").annotate(total=Sum("total"))
    pedidos_por_medio = Pedido.objects.values("medio_pago__id").annotate(total=Sum("sub_total"))

    # Crear un diccionario con los valores iniciales
    initial_data = []
    medios_existentes = set()

    for compra in compras_por_medio:
        medio_id = compra["medio_pago__id"]
        initial_data.append({
            "medio_pago": medio_id,
            "base": 300,  # Base fija de ejemplo
            "compra": compra["total"] or 0,
            "venta": 0,
            "total": -(compra["total"] or 0)
        })
        medios_existentes.add(medio_id)

    for pedido in pedidos_por_medio:
        medio_id = pedido["medio_pago__id"]
        if medio_id in medios_existentes:
            for data in initial_data:
                if data["medio_pago"] == medio_id:
                    data["venta"] = pedido["total"] or 0
                    data["total"] = data["venta"] - data["compra"]
        else:
            initial_data.append({
                "medio_pago": medio_id,
                "base": 300,
                "compra": 0,
                "venta": pedido["total"] or 0,
                "total": pedido["total"] or 0
            })

    CajaDetalleFormSet = formset_factory(CajaDetalleForm, extra=0)
    formset = CajaDetalleFormSet(initial=initial_data)

    if request.method == "POST":
        caja_form = CajaForm(request.POST, instance=caja)
        formset = CajaDetalleFormSet(request.POST)

        if caja_form.is_valid() and formset.is_valid():
            caja = caja_form.save()
            for form in formset:
                if form.cleaned_data:
                    detalle = form.save(commit=False)  # No guardamos aún
                    detalle.caja = caja  # Asignamos la caja manualmente
                    detalle.save()  # Ahora sí guardamos
            return redirect("detalle_caja", caja_id=caja.id)
    else:
        caja_form = CajaForm(instance=caja)

    return render(request, "caja/cerrar_caja.html", {
        "caja_form": caja_form,
        "formset": formset,
    })


def lista_cierres_caja(request):
    cajas = Caja.objects.all().order_by("-fecha")  # Ordenar por fecha descendente
    return render(request, "caja/lista_cierres_caja.html", {"cajas": cajas})

