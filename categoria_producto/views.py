from django.shortcuts import render, redirect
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