from django.views.generic import DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView
from django.db.models import Sum
from django.views.generic.edit import DeleteView
from django.views.generic.edit import UpdateView
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from insumo.models import Insumo

from django.views.generic import TemplateView
from django.shortcuts import render, redirect
from django.views.generic import View
from django.forms import inlineformset_factory
from .models import Compra, CompraInsumo
from .forms import CompraForm, CompraInsumoForm,CompraInsumoFormSet
from establecimiento.mixins import obtener_establecimiento_desde_sesion

class CompraView(ListView):
    model = Compra
    template_name = "compra/compra.html"
    context_object_name = "compras"
    ordering = ['-fecha']  # Esta sigue siendo una lista

    def get_queryset(self):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        return Compra.objects.filter(establecimiento=establecimiento).order_by(*self.ordering)


def crear_compra(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)  # Obtener el establecimiento desde la sesión
    
    if request.method == 'POST':
        compra_form = CompraForm(request.POST)
        formset = CompraInsumoFormSet(request.POST)

        if compra_form.is_valid() and formset.is_valid():
            compra = compra_form.save(commit=False)
            compra.establecimiento = establecimiento  # Asignar el establecimiento a la compra
            compra.save()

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
    # Obtener el establecimiento desde la sesión
    establecimiento = obtener_establecimiento_desde_sesion(request)
    
    try:
        # Filtrar el insumo por el establecimiento
        insumo = Insumo.objects.get(id=insumo_id, establecimiento=establecimiento)
        return JsonResponse({'medida': insumo.medida.medida})
    except Insumo.DoesNotExist:
        return JsonResponse({'error': 'Insumo no encontrado o no pertenece al establecimiento'}, status=404)

    
class TotalComprasPorMedioView(TemplateView):
    template_name = "compra/total_compras_por_medio.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Obtener el establecimiento desde la sesión
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        
        # Filtrar las compras por establecimiento
        compras_por_medio = Compra.objects.filter(establecimiento=establecimiento) \
            .values('medio_pago__nombre').annotate(total=Sum('total'))
        
        context['compras_por_medio'] = compras_por_medio
        return context
    



def editar_compra(request, pk):
    compra = get_object_or_404(Compra, pk=pk)
    establecimiento = obtener_establecimiento_desde_sesion(request)

    if request.method == 'POST':
        compra_form = CompraForm(request.POST, instance=compra)
        formset = CompraInsumoFormSet(request.POST, instance=compra)

        if compra_form.is_valid() and formset.is_valid():
            compra = compra_form.save(commit=False)
            compra.establecimiento = establecimiento
            compra.save()

            formset.save()

            # Puedes recalcular stock si lo deseas
            return redirect('compra')
    else:
        compra_form = CompraForm(instance=compra)
        formset = CompraInsumoFormSet(instance=compra)

    return render(request, 'compra/editar_compra.html', {
        'compra_form': compra_form,
        'formset': formset,
    })

class EliminarCompraView(DeleteView):
    model = Compra
    template_name = "compra/eliminar_compra.html"
    success_url = reverse_lazy('compra')

    def get_queryset(self):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        return Compra.objects.filter(establecimiento=establecimiento)
