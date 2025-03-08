from django.shortcuts import render, redirect
from django.views.generic import ListView
from .models import Producto, Subproducto
from django.http import JsonResponse
from .forms import ProductoForm, SubproductoFormSet

# Vista para listar productos
class ProductoListView(ListView):
    model = Producto
    template_name = 'producto/lista_producto.html'
    context_object_name = 'productos'

# Vista para crear producto con subproductos
def crear_producto(request):
    if request.method == 'POST':
        producto_form = ProductoForm(request.POST, request.FILES)
        subproducto_formset = SubproductoFormSet(request.POST, queryset=Subproducto.objects.none())

        if producto_form.is_valid() and subproducto_formset.is_valid():
            # Guarda el producto principal
            producto = producto_form.save()
            
            # Guarda cada subproducto asociado al producto principal
            for form in subproducto_formset:
                if form.cleaned_data:
                    subproducto = form.save(commit=False)
                    subproducto.producto_padre = producto
                    subproducto.save()
                    
            return redirect('producto_list')  # Cambia a la URL deseada después de guardar el producto

    else:
        producto_form = ProductoForm()
        subproducto_formset = SubproductoFormSet(queryset=Subproducto.objects.none())

    return render(request, 'producto/crear_producto.html', {
        'producto_form': producto_form,
        'subproducto_formset': subproducto_formset,
    })
def get_subproductos(request, producto_id):
    # Filtrar subproductos relacionados con el producto seleccionado
    subproductos = Subproducto.objects.filter(producto_id=producto_id)
    
    # Crear una lista de subproductos en formato JSON
    subproductos_data = [
        {
            "id": subproducto.id,
            "nombre": subproducto.nombre,
            "precio": subproducto.precio,
            # Añade más campos según el modelo Subproducto
        }
        for subproducto in subproductos
    ]

    return JsonResponse(subproductos_data, safe=False)