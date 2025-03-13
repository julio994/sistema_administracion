from django.views.generic import DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView

from django.views.generic import TemplateView
from django.shortcuts import render, redirect
from django.views.generic import View
from django.forms import inlineformset_factory
from .models import Compra, CompraInsumo
from .forms import CompraForm, CompraInsumoForm, CompraInsumoFormSet


class CompraView(ListView):
    model = Compra
    template_name = "compra/compra.html"
    context_object_name = "compras"


class CreateCompraView(TemplateView):
    template_name = 'compra/crear_compra.html'

    def get(self, request, *args, **kwargs):
        form = CompraForm()
        formset = CompraInsumoFormSet()
        return self.render_to_response({'form': form, 'formset': formset})

    def post(self, request, *args, **kwargs):
        form = CompraForm(request.POST)
        formset = CompraInsumoFormSet(request.POST)

        if form.is_valid():
            compra = form.save()
            print(f'Compra guardada con ID: {compra.id}')  # DEBUG
            formset.instance = compra

            if formset.is_valid():
                formset.save()
                print('Insumos guardados correctamente')  # DEBUG
                return redirect('compra')
            else:
                print('Error en formset:', formset.errors)  # DEBUG
        else:
            print('Error en form:', form.errors)  # DEBUG

        return self.render_to_response({'form': form, 'formset': formset})