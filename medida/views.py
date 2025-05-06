from django.shortcuts import render
from django.views import generic
from django.urls import reverse_lazy
from .models import Medida
from .forms import MedidaForm
from rest_framework.response import Response
from establecimiento.mixins import obtener_establecimiento_desde_sesion


class MedidaFormView(generic.FormView):
    template_name = "medida/crear_medida.html"
    form_class = MedidaForm
    success_url = reverse_lazy('crear_medida')

    def form_valid(self, form):
        medida = form.save(commit=False)
        medida.establecimiento = obtener_establecimiento_desde_sesion(self.request)
        medida.save()
        return super().form_valid(form)

class MedidaListView(generic.ListView):
    model = Medida
    template_name = 'medida/lista_medidas.html'
    context_object_name = 'medidas'

    def get_queryset(self):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        return Medida.objects.filter(establecimiento=establecimiento)
