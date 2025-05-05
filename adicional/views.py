from django.shortcuts import render, redirect
from .models import Adicional, ProductoAdicional
from .forms import AdicionalForm, ProductoAdicionalFormSet
from establecimiento.mixins import obtener_establecimiento_desde_sesion  # Importa el mixin


def lista_adicional(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    adicionales = Adicional.objects.filter(establecimiento=establecimiento).prefetch_related('producto_adicional')
    return render(request, 'adicional/adicional.html', {'adicionales': adicionales})


def crear_adicional(request):
    if request.method == "POST":
        adicional_form = AdicionalForm(request.POST)
        ProductoAdicional_formset = ProductoAdicionalFormSet(request.POST, queryset=ProductoAdicional.objects.none())

        if adicional_form.is_valid() and ProductoAdicional_formset.is_valid():
            adicional = adicional_form.save(commit=False)
            adicional.establecimiento = obtener_establecimiento_desde_sesion(request)  # asigna el establecimiento
            adicional.save()

            producto_adicionales = ProductoAdicional_formset.save(commit=False)
            for producto_adicional in producto_adicionales:
                producto_adicional.adicional = adicional
                producto_adicional.save()

            return redirect('lista_adicional')

    else:
        adicional_form = AdicionalForm()
        ProductoAdicional_formset = ProductoAdicionalFormSet(queryset=ProductoAdicional.objects.none())

    return render(request, "adicional/crear_adicional.html", {
        "adicional_form": adicional_form,
        "ProductoAdicional_formset": ProductoAdicional_formset,
    })