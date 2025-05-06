from django.shortcuts import render
from django.views import generic
from django.urls import reverse_lazy
from .models import Medio
from .forms import MedioForm
from rest_framework.response import Response
from establecimiento.mixins import obtener_establecimiento_desde_sesion


class MedioFormView(generic.FormView):
    template_name = "medio/crear_medio.html"
    form_class = MedioForm
    success_url = reverse_lazy('crear_medio')

    def form_valid(self, form):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        medio = form.save(commit=False)
        medio.establecimiento = establecimiento
        medio.save()
        return super().form_valid(form)

class MedioListView(generic.ListView):
    model = Medio
    template_name = 'medio/lista_medio.html'
    context_object_name = 'medios'

    def get_queryset(self):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        return Medio.objects.filter(establecimiento=establecimiento)
