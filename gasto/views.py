from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView
from django.db.models import Sum
from .models import CategoriaGasto, Gasto
from .forms import CategoriaGastoForm, GastoForm
from establecimiento.mixins import obtener_establecimiento_desde_sesion


# === VISTAS DE CATEGORÍA DE GASTO ===

def listar_categorias_gasto(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    categorias = CategoriaGasto.objects.filter(establecimiento=establecimiento)
    return render(request, 'gasto/lista_categorias.html', {'categorias': categorias})

def crear_categoria_gasto(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    
    if request.method == 'POST':
        form = CategoriaGastoForm(request.POST)
        if form.is_valid():
            categoria = form.save(commit=False)
            categoria.establecimiento = establecimiento
            categoria.save()
            return redirect('lista_categorias_gasto')
    else:
        form = CategoriaGastoForm()
    
    return render(request, 'gasto/crear_categoria.html', {'form': form})

# === VISTAS DE GASTO ===

def listar_gastos(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)
    gastos = Gasto.objects.select_related('categoria', 'medio_pago').filter(establecimiento=establecimiento)
    return render(request, 'gasto/lista_gastos.html', {'gastos': gastos})


def crear_gasto(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)

    if request.method == 'POST':
        form = GastoForm(request.POST)
        if form.is_valid():
            gasto = form.save(commit=False)
            gasto.establecimiento = establecimiento
            gasto.save()
            return redirect('lista_gastos')
    else:
        form = GastoForm()
    
    return render(request, 'gasto/crear_gasto.html', {'form': form})


class TotalGastosPorMedioView(TemplateView):
    template_name = "gasto/total_gastos_por_medio.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        establecimiento = obtener_establecimiento_desde_sesion(self.request)

        # Filtrar gastos por establecimiento
        gastos_por_medio = (
            Gasto.objects
            .filter(establecimiento=establecimiento)
            .values('medio_pago__nombre')
            .annotate(total=Sum('valor'))
        )

        context['gastos_por_medio'] = gastos_por_medio
        return context
