from django.shortcuts import render
from django.views import generic
from django.urls import reverse_lazy
from .forms import ProductoForm

class ProductoFormView(generic.FormView):
    template_name= "producto/crear_producto.html"
    form_class=  ProductoForm
    success_url= reverse_lazy('crear_producto')


    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
