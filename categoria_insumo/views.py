from django.shortcuts import render, redirect
from .models import Categoria_insumo
from .forms import CategoriaInsumoForm

def categoria_insumo(request):
    categorias= Categoria_insumo.objects.all()
    return render(request,"categoria_insumo/categoria_insumo.html",{"categorias":categorias})

def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaInsumoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categoria_insumo_list')
    else:
        form = CategoriaInsumoForm()
    
    return render(request, 'categoria_insumo/crear_categoria_insumo.html', {'form': form})