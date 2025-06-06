from django.shortcuts import render, redirect,get_object_or_404
from django.forms import inlineformset_factory
from .models import Receta, RecetaDetalle
from .forms import RecetaForm, RecetaDetalleFormSet
from establecimiento.mixins import obtener_establecimiento_desde_sesion
from django.contrib import messages
from .models import Articulo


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


def detalle_receta(request, pk):
    # tu lógica aquí
    receta = get_object_or_404(Receta, pk=pk)
    return render(request, 'receta/detalle_receta.html', {'receta': receta})

def ver_receta(request, articulo_id):
    """
    Vista para mostrar la receta de un artículo específico
    """
    establecimiento_id = request.session.get("establecimiento_id")
    
    # Obtener el artículo del establecimiento actual
    articulo = get_object_or_404(
        Articulo, 
        id=articulo_id, 
        establecimiento_id=establecimiento_id
    )
    
    try:
        # Buscar la receta asociada al artículo
        receta = Receta.objects.get(articulo=articulo)
        # Obtener todos los detalles de la receta
        detalles = RecetaDetalle.objects.filter(receta=receta).select_related('insumo', 'medida')
    except Receta.DoesNotExist:
        # Si no existe receta, mostrar mensaje
        messages.error(request, f'No existe receta para el artículo "{articulo.nombre}"')
        receta = None
        detalles = []
    
    context = {
        'articulo': articulo,
        'receta': receta,
        'detalles': detalles,
    }
    
    return render(request, 'receta/ver_receta.html', context)

