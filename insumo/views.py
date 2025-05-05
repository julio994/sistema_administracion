from django.shortcuts import render
from django.views import generic
from django.urls import reverse_lazy
from .models import Insumo
from .forms import InsumoForm
from establecimiento.mixins import obtener_establecimiento_desde_sesion  # importa el mixin

class InsumoFormView(generic.FormView):
    template_name = "insumo/crear_insumo.html"
    form_class = InsumoForm
    success_url = reverse_lazy('lista_insumo')

    def form_valid(self, form):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        insumo = form.save(commit=False)
        insumo.establecimiento = establecimiento  # asigna el establecimiento
        insumo.save()
        return super().form_valid(form)

class InsumoListView(generic.ListView):
    model = Insumo
    template_name = 'insumo/insumo.html'
    context_object_name = 'insumos'

    def get_queryset(self):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        return Insumo.objects.filter(establecimiento=establecimiento)