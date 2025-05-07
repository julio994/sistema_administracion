from django.shortcuts import render, redirect
from .models import Complemento, Subproducto
from .forms import ComplementoForm, SubproductoFormSet
from establecimiento.mixins import obtener_establecimiento_desde_sesion


def lista_complementos(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    complementos = Complemento.objects.filter(establecimiento=establecimiento).prefetch_related('subproductos')
    return render(request, 'complemento/lista_complementos.html', {'complementos': complementos})

def crear_complemento(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)

    if request.method == "POST":
        complemento_form = ComplementoForm(request.POST)

        if complemento_form.is_valid():
            complemento = complemento_form.save(commit=False)
            complemento.establecimiento = establecimiento
            complemento.save()

            subproducto_formset = SubproductoFormSet(request.POST, instance=complemento)

            if subproducto_formset.is_valid():
                subproducto_formset.save()
                return redirect('listar_complementos')
        else:
            subproducto_formset = SubproductoFormSet(request.POST)
    else:
        complemento_form = ComplementoForm()
        subproducto_formset = SubproductoFormSet()

    return render(request, "complemento/crear_complemento.html", {
        "complemento_form": complemento_form,
        "subproducto_formset": subproducto_formset,
    })
