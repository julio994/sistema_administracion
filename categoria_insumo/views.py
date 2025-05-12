from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.contrib import messages
from .models import Categoria_insumo
from .forms import CategoriaInsumoForm
from establecimiento.mixins import obtener_establecimiento_desde_sesion

def categoria_insumo(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    categorias = Categoria_insumo.objects.filter(establecimiento=establecimiento)
    return render(request, "categoria_insumo/categoria_insumo.html", {"categorias": categorias})

def crear_categoria(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)

    if request.method == 'POST':
        form = CategoriaInsumoForm(request.POST)
        if form.is_valid():
            categoria = form.save(commit=False)
            categoria.establecimiento = establecimiento  # Asignamos el establecimiento
            categoria.save()
            return redirect('categoria_insumo_list')
    else:
        form = CategoriaInsumoForm()
    
    return render(request, 'categoria_insumo/crear_categoria_insumo.html', {'form': form})


def editar_categoria(request, pk):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    categoria = get_object_or_404(Categoria_insumo, pk=pk, establecimiento=establecimiento)

    if request.method == 'POST':
        form = CategoriaInsumoForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect('categoria_insumo_list')
    else:
        form = CategoriaInsumoForm(instance=categoria)

    return render(request, 'categoria_insumo/editar_categoria_insumo.html', {'form': form, 'categoria': categoria})


def eliminar_categoria(request, pk):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    categoria = get_object_or_404(Categoria_insumo, pk=pk, establecimiento=establecimiento)

    if request.method == 'POST':
        categoria.delete()
        messages.success(request, 'Categoría eliminada exitosamente.')
        return redirect('categoria_insumo_list')

    return render(request, 'categoria_insumo/eliminar_categoria_insumo.html', {'categoria': categoria})
