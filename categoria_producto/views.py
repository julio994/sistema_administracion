from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.contrib import messages
from .models import Categoria_producto
from .forms import CategoriaProductoForm
from establecimiento.mixins import obtener_establecimiento_desde_sesion

def categoria_producto(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    categorias = Categoria_producto.objects.filter(establecimiento=establecimiento)
    return render(request, "categoria_producto/categoria_producto.html", {"categorias": categorias})

def crear_categoria(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)

    if request.method == 'POST':
        form = CategoriaProductoForm(request.POST)
        if form.is_valid():
            categoria = form.save(commit=False)
            categoria.establecimiento = establecimiento  # asignamos establecimiento
            categoria.save()
            return redirect('categoria_producto_list')
    else:
        form = CategoriaProductoForm()

    return render(request, 'categoria_producto/crear_categoria_producto.html', {'form': form})

def editar_categoria(request, pk):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    categoria = get_object_or_404(Categoria_producto, pk=pk, establecimiento=establecimiento)

    if request.method == 'POST':
        form = CategoriaProductoForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, "Categoría actualizada correctamente.")
            return redirect('categoria_producto_list')
    else:
        form = CategoriaProductoForm(instance=categoria)

    return render(request, 'categoria_producto/editar_categoria_producto.html', {
        'form': form,
        'categoria': categoria,
    })

# Eliminar
def eliminar_categoria(request, pk):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    categoria = get_object_or_404(Categoria_producto, pk=pk, establecimiento=establecimiento)

    if request.method == 'POST':
        categoria.delete()
        messages.success(request, "Categoría eliminada correctamente.")
        return redirect('categoria_producto_list')

    return render(request, 'categoria_producto/eliminar_categoria_producto.html', {
        'categoria': categoria,
    })