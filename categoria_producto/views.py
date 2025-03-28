from django.shortcuts import render, redirect
from .models import Categoria_producto
from .forms import CategoriaProductoForm

def categoria_producto(request):
    categorias= Categoria_producto.objects.all()
    return render(request,"categoria_producto/categoria_producto.html",{"categorias":categorias})

def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categoria_producto_list')
    else:
        form = CategoriaProductoForm()
    
    return render(request, 'categoria_producto/crear_categoria_producto.html', {'form': form})



def categorias_navbar(request):
    categorias = Categoria_producto.objects.all()
    return {"categorias": categorias}  