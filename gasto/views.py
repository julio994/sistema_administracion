from django.shortcuts import render, redirect, get_object_or_404
from .models import CategoriaGasto, Gasto
from .forms import CategoriaGastoForm, GastoForm

# === VISTAS DE CATEGORÍA DE GASTO ===

def listar_categorias_gasto(request):
    categorias = CategoriaGasto.objects.all()
    return render(request, 'gasto/lista_categorias.html', {'categorias': categorias})

def crear_categoria_gasto(request):
    if request.method == 'POST':
        form = CategoriaGastoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_categorias_gasto')
    else:
        form = CategoriaGastoForm()
    return render(request, 'gasto/crear_categoria.html', {'form': form})


# === VISTAS DE GASTO ===

def listar_gastos(request):
    gastos = Gasto.objects.select_related('categoria', 'medio_pago').all()
    return render(request, 'gasto/lista_gastos.html', {'gastos': gastos})

def crear_gasto(request):
    if request.method == 'POST':
        form = GastoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_gastos')
    else:
        form = GastoForm()
    return render(request, 'gasto/crear_gasto.html', {'form': form})