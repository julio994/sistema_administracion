from django.shortcuts import render, redirect,get_object_or_404
from django.forms import inlineformset_factory
from .models import Receta, RecetaDetalle
from .forms import RecetaForm, RecetaDetalleFormSet
from establecimiento.mixins import obtener_establecimiento_desde_sesion


# Vista para listar recetas
def listar_recetas(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    recetas = Receta.objects.filter(establecimiento=establecimiento)
    return render(request, 'receta/receta.html', {'recetas': recetas})

def listar_receta_detalles(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    receta_detalles = RecetaDetalle.objects.filter(receta__establecimiento=establecimiento)
    return render(request, 'receta/detalle_receta.html', {'receta_detalles': receta_detalles})


def crear_receta(request):
    if request.method == 'POST':
        receta_form = RecetaForm(request.POST)
        formset = RecetaDetalleFormSet(request.POST)

        if receta_form.is_valid() and formset.is_valid():
            establecimiento = obtener_establecimiento_desde_sesion(request)
            receta = receta_form.save(commit=False)
            receta.establecimiento = establecimiento
            receta.save()
            
            detalles = formset.save(commit=False)
            for detalle in detalles:
                detalle.receta = receta
                detalle.save()

            return redirect('receta_list')
    else:
        receta_form = RecetaForm()
        formset = RecetaDetalleFormSet()

    return render(request, 'receta/crear_receta.html', {
        'receta_form': receta_form,
        'formset': formset,
    })


def detalle_receta(request, receta_id):
    receta = get_object_or_404(Receta, id=receta_id)
    detallerecetas = RecetaDetalle.objects.filter(receta=receta)

    return render(request, 'receta/detalle_receta.html', {
        'receta': receta,
        'detallerecetas': detallerecetas
    })