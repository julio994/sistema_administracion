from django.shortcuts import render
from django.views import generic

from django.urls import reverse_lazy
from .models import Insumo
from .forms import InsumoForm

class InsumoFormView(generic.FormView):
    template_name= "insumo/crear_insumo.html"
    form_class=  InsumoForm
    success_url= reverse_lazy('crear_insumo')


    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
    

class InsumoListView(generic.ListView):
    model= Insumo
    template_name= 'insumo/insumo.html'
    context_object_name= 'insumos'
