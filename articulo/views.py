# views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Articulo
from .forms import ArticuloForm
from categoria_producto.models import Categoria_producto
from establecimiento.models import Establecimiento
from establecimiento.mixins import obtener_establecimiento_desde_sesion 
from receta.models import Receta, RecetaDetalle
from django.contrib import messages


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

# En tu views.py de articulo
def lista_articulos(request):
    establecimiento_id = request.session.get("establecimiento_id")
    
    # Usar select_related para optimizar las consultas
    articulos = Articulo.objects.filter(
        establecimiento_id=establecimiento_id
    ).select_related(
        'categoria_producto', 
        'complemento', 
        'adicional', 
        'receta'  # Esto permitirá acceder a articulo.receta sin queries adicionales
    ).prefetch_related(
        'complemento__subproductos'
    )
    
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
