from django.shortcuts import render
from django.views import generic
from django.urls import reverse_lazy
from .models import Estacion
from .forms import EstacionForm
from rest_framework.response import Response

class EstacionFormView(generic.FormView):
    template_name= "estacion/crear_estacion.html"
    form_class=  EstacionForm
    success_url= reverse_lazy('crear_estacion')


    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
    

class EstacionListView(generic.ListView):
    model= Estacion
    template_name= 'estacion/lista_estacion.html'
    context_object_name= 'estaciones'
