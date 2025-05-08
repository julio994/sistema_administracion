# views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Articulo
from .forms import ArticuloForm
from categoria_producto.models import Categoria_producto
from establecimiento.models import Establecimiento
from establecimiento.mixins import obtener_establecimiento_desde_sesion 

def crear_articulo(request):
    # ✅ PASO SEGURO PARA OBTENER EL ESTABLECIMIENTO DESDE LA SESIÓN
    establecimiento_id = request.session.get("establecimiento_id")
    if not establecimiento_id:
        # Puedes redirigir o mostrar un mensaje si no hay establecimiento seleccionado
        return redirect("seleccionar_establecimiento")  # cambia esto por tu vista real

    establecimiento = get_object_or_404(Establecimiento, id=establecimiento_id)

    if request.method == "POST":
        form = ArticuloForm(request.POST, request.FILES)
        if form.is_valid():
            articulo = form.save(commit=False)
            articulo.establecimiento = establecimiento  # ← Aquí lo estás usando correctamente
            articulo.save()
            return redirect("lista_articulos")
    else:
        form = ArticuloForm()

    return render(request, "articulo/crear_articulo.html", {
        "form": form,
        "establecimiento": establecimiento  # opcional si quieres mostrarlo en el template
    })

def productos_por_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria_producto, id=categoria_id)
    articulos = Articulo.objects.filter(categoria_producto=categoria)
    return render(request, "articulo/productos_categoria.html", {"categoria": categoria, "articulos": articulos})

def lista_articulos(request):
    establecimiento_id = request.session.get("establecimiento_id")
    articulos = Articulo.objects.filter(establecimiento_id=establecimiento_id)
    return render(request, "articulo/lista_articulos.html", {"articulos": articulos})

def editar_articulo(request, pk):
    articulo = get_object_or_404(Articulo, pk=pk)

    if request.method == "POST":
        form = ArticuloForm(request.POST, request.FILES, instance=articulo)
        if form.is_valid():
            form.save()
            return redirect("lista_articulos")
    else:
        form = ArticuloForm(instance=articulo)

    return render(request, "articulo/editar_articulo.html", {
        "form": form,
        "articulo": articulo
    })

def eliminar_articulo(request, pk):
    articulo = get_object_or_404(Articulo, pk=pk)

    if request.method == "POST":
        articulo.delete()
        return redirect("lista_articulos")

    return render(request, "articulo/eliminar_articulo.html", {
        "articulo": articulo
    })

