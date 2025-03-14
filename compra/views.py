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
from .forms import CompraForm, CompraInsumoForm, CompraInsumoFormSet


class CompraView(ListView):
    model = Compra
    template_name = "compra/compra.html"
    context_object_name = "compras"
    ordering = ['-fecha']  # Ordenar por fecha descendente

    
class CreateCompraView(TemplateView):
    template_name = 'compra/crear_compra.html'

    def get(self, request, *args, **kwargs):
        form = CompraForm()
        formset = CompraInsumoFormSet(queryset=CompraInsumo.objects.none())  # Evitar formset con datos previos incorrectos
        return self.render_to_response({'form': form, 'formset': formset})

    def post(self, request, *args, **kwargs):
        form = CompraForm(request.POST)
        formset = CompraInsumoFormSet(request.POST)

        if form.is_valid():
            compra = form.save()
            formset.instance = compra  # Asigna la compra al formset

            if formset.is_valid():
                compra_insumos = formset.save(commit=False)
                for compra_insumo in compra_insumos:
                    if not compra_insumo.insumo:  # Si no tiene insumo, no lo guardamos
                        continue
                    compra_insumo.compra = compra  # Asignamos la compra antes de guardar
                    compra_insumo.save()
                formset.save_m2m()
                return redirect('compra')

        return self.render_to_response({'form': form, 'formset': formset})



class GetMedidaInsumoView(View):
    def get(self, request, insumo_id, *args, **kwargs):
        try:
            insumo = Insumo.objects.get(id=insumo_id)
            return JsonResponse({"medida": insumo.medida.nombre})
        except Insumo.DoesNotExist:
            return JsonResponse({"error": "Insumo no encontrado"}, status=404)
        

class TotalComprasPorMedioView(TemplateView):
    template_name = "compra/total_compras_por_medio.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Obtener los totales de compras agrupados por medio de pago
        compras_por_medio = Compra.objects.values('medio_pago__nombre').annotate(total=Sum('total'))
        
        context['compras_por_medio'] = compras_por_medio
        return context