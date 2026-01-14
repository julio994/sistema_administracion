from django.shortcuts import render
from django.views import generic
from django.urls import reverse_lazy
from .models import Insumo
from estacion.models import Estacion
from .forms import InsumoForm
from establecimiento.mixins import obtener_establecimiento_desde_sesion

class InsumoFormView(generic.FormView):
    template_name = "insumo/crear_insumo.html"
    form_class = InsumoForm
    success_url = reverse_lazy('lista_insumo')

    def form_valid(self, form):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        insumo = form.save(commit=False)
        insumo.establecimiento = establecimiento
        insumo.save()
        return super().form_valid(form)

class InsumoListView(generic.ListView):
    model = Insumo
    template_name = 'insumo/lista_insumo.html'
    context_object_name = 'insumos'

    def get_queryset(self):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        estacion_id = self.request.GET.get('estacion')
        queryset = Insumo.objects.filter(establecimiento=establecimiento)
        if estacion_id:
            queryset = queryset.filter(estacion_id=estacion_id)
        return queryset.order_by('categoria_insumo__name')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        insumos = self.get_queryset()
        estaciones = Estacion.objects.all()
        estacion_actual_id = self.request.GET.get('estacion')

        insumos_por_categoria = {}
        for insumo in insumos:
            categoria = insumo.categoria_insumo.name
            if categoria not in insumos_por_categoria:
                insumos_por_categoria[categoria] = []
            insumos_por_categoria[categoria].append(insumo)

        context['insumos_por_categoria'] = insumos_por_categoria
        context['estaciones'] = estaciones
        context['estacion_actual_id'] = int(estacion_actual_id) if estacion_actual_id else None
        return context
    

from django.views.generic.edit import UpdateView

class InsumoUpdateView(UpdateView):
    model = Insumo
    form_class = InsumoForm
    template_name = 'insumo/editar_insumo.html'
    success_url = reverse_lazy('lista_insumo')

    def form_valid(self, form):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        insumo = form.save(commit=False)
        insumo.establecimiento = establecimiento
        insumo.save()
        return super().form_valid(form)

from django.views.generic.edit import DeleteView

class InsumoDeleteView(DeleteView):
    model = Insumo
    template_name = 'insumo/eliminar_insumo.html'
    success_url = reverse_lazy('lista_insumo')




