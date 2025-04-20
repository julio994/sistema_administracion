from django.shortcuts import render, redirect,get_object_or_404
from django.forms import inlineformset_factory
from .models import Receta, RecetaDetalle
from .forms import RecetaForm, RecetaDetalleFormSet

# Vista para listar recetas
def listar_recetas(request):
    recetas = Receta.objects.all()
    return render(request, 'receta/receta.html', {'recetas': recetas})

def listar_receta_detalles(request):
    receta_detalles = RecetaDetalle.objects.all()
    return render(request, 'receta/detalle_receta.html', {'receta_detalles': receta_detalles})

def crear_receta(request):
    if request.method == 'POST':
        receta_form = RecetaForm(request.POST)
        formset = RecetaDetalleFormSet(request.POST)

        if receta_form.is_valid() and formset.is_valid():
            receta = receta_form.save()
            detalles = formset.save(commit=False)
            for detalle in detalles:
                detalle.receta = receta  # Asocia cada detalle a la compra
                detalle.save()
            return redirect('receta_list')  # Redirige después de guardar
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