from django.shortcuts import render, redirect
from .models import Complemento, Subproducto
from .forms import ComplementoForm, SubproductoFormSet


def lista_complementos(request):
    complementos = Complemento.objects.prefetch_related('subproductos').all()
    return render(request, 'complemento/lista_complementos.html', {'complementos': complementos})


def crear_complemento(request):
    if request.method == "POST":
        complemento_form = ComplementoForm(request.POST)
        subproducto_formset = SubproductoFormSet(request.POST, queryset=Subproducto.objects.none())

        if complemento_form.is_valid() and subproducto_formset.is_valid():
            complemento = complemento_form.save()
            subproductos = subproducto_formset.save(commit=False)

            for subproducto in subproductos:
                subproducto.producto_padre = complemento
                subproducto.save()

            return redirect('listar_complementos')  # Redirigir a la lista de complementos

    else:
        complemento_form = ComplementoForm()
        subproducto_formset = SubproductoFormSet(queryset=Subproducto.objects.none())

    return render(request, "complemento/crear_complemento.html", {
        "complemento_form": complemento_form,
        "subproducto_formset": subproducto_formset,
    })
