# views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Articulo
from .forms import ArticuloForm
from categoria_producto.models import Categoria_producto

def crear_articulo(request):
    if request.method == "POST":
        form = ArticuloForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("lista_articulos")
    else:
        form = ArticuloForm()
    return render(request, "articulo/crear_articulo.html", {"form": form})

def lista_articulos(request):
    articulos = Articulo.objects.all()
    return render(request, "articulo/lista_articulos.html", {"articulos": articulos})



def productos_por_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria_producto, id=categoria_id)
    articulos = Articulo.objects.filter(categoria_producto=categoria)
    return render(request, "articulo/productos_categoria.html", {"categoria": categoria, "articulos": articulos})
