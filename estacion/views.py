# views.py
from django.shortcuts import render
from django.views import generic
from django.urls import reverse_lazy
from .models import Estacion
from .forms import EstacionForm
from rest_framework.response import Response
from establecimiento.mixins import obtener_establecimiento_desde_sesion

class EstacionFormView(generic.FormView):
    template_name = "estacion/crear_estacion.html"
    form_class = EstacionForm
    success_url = reverse_lazy('crear_estacion')

    def form_valid(self, form):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        estacion = form.save(commit=False)
        estacion.establecimiento = establecimiento
        estacion.save()
        return super().form_valid(form)

class EstacionListView(generic.ListView):
    model = Estacion
    template_name = 'estacion/lista_estacion.html'
    context_object_name = 'estaciones'

    def get_queryset(self):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        return Estacion.objects.filter(establecimiento=establecimiento)
