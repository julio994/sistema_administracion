from django.views.generic import DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView
from django.db.models import Sum

from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from insumo.models import Insumo

from django.views.generic import TemplateView
from django.shortcuts import render, redirect
from django.views.generic import View
from django.forms import inlineformset_factory
from .models import Compra, CompraInsumo
from .forms import CompraForm, CompraInsumoForm,CompraInsumoFormSet


class CompraView(ListView):
    model = Compra
    template_name = "compra/compra.html"
    context_object_name = "compras"
    ordering = ['-fecha']  # Ordenar por fecha descendente

 
def crear_compra(request):
    if request.method == 'POST':
        compra_form = CompraForm(request.POST)
        formset = CompraInsumoFormSet(request.POST)

        if compra_form.is_valid() and formset.is_valid():
            compra = compra_form.save()
            detalles = formset.save(commit=False)

            for detalle in detalles:
                detalle.compra = compra
                detalle.medida = detalle.insumo.medida.medida
                detalle.save()

    # Actualizar la cantidad_compra del insumo
                insumo = detalle.insumo
                insumo.cantidad_compra += detalle.cantidad
                insumo.save()

            return redirect('compra')
    else:
        compra_form = CompraForm()
        formset = CompraInsumoFormSet()

    return render(request, 'compra/crear_compra.html', {
        'compra_form': compra_form,
        'formset': formset,
    })

def obtener_medida(request, insumo_id):
    try:
        insumo = Insumo.objects.get(id=insumo_id)
        return JsonResponse({'medida': insumo.medida.medida})
    except Insumo.DoesNotExist:
        return JsonResponse({'error': 'Insumo no encontrado'}, status=404)

class TotalComprasPorMedioView(TemplateView):
    template_name = "compra/total_compras_por_medio.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Obtener los totales de compras agrupados por medio de pago
        compras_por_medio = Compra.objects.values('medio_pago__nombre').annotate(total=Sum('total'))
        
        context['compras_por_medio'] = compras_por_medio
        return context