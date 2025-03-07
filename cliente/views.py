from django.shortcuts import render
from django.views import generic
from django.urls import reverse_lazy
from .models import Cliente
from .forms import ClienteForm
from rest_framework.response import Response

class ClienteFormView(generic.FormView):
    template_name= "cliente/crear_cliente.html"
    form_class=  ClienteForm
    success_url= reverse_lazy('crear_cliente')


    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
    

class ClienteListView(generic.ListView):
    model= Cliente
    template_name= "cliente/lista_cliente.html"
    context_object_name= 'clientes'
