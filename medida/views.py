from django.shortcuts import render
from django.views import generic
from django.urls import reverse_lazy
from .models import Medida
from .forms import MedidaForm
from rest_framework.response import Response

class MedidaFormView(generic.FormView):
    template_name= "medida/crear_medida.html"
    form_class=  MedidaForm
    success_url= reverse_lazy('crear_medida')


    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
    

class MedidaListView(generic.ListView):
    model= Medida
    template_name= 'medida/lista_medidas.html'
    context_object_name= 'medidas'
