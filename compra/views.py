from django.views.generic import DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView


from django.shortcuts import render, redirect
from django.views.generic import View
from django.forms import inlineformset_factory
from .models import Compra, CompraInsumo
from .forms import CompraForm, CompraInsumoForm, CompraInsumoFormSet


class CompraView(ListView):
    model = Compra
    template_name = "compra/compra.html"
    context_object_name = "compras"


    

class CreateCompraView(LoginRequiredMixin, View):
    def get(self, request):
        compra_form = CompraForm()
        formset = CompraInsumoFormSet(queryset=CompraInsumo.objects.none())  # Formset vacío
        return render(request, "compra/crear_compra.html", {"compra_form": compra_form, "formset": formset})

    def post(self, request):
        compra_form = CompraForm(request.POST)
        formset = CompraInsumoFormSet(request.POST)

        if compra_form.is_valid() and formset.is_valid():
            compra = compra_form.save()  # Guardar la compra
            detalles = formset.save(commit=False)  # No guardar aún los detalles

            for detalle in detalles:
                detalle.compra = compra  # Asignar la compra a cada detalle
                detalle.save()

            formset.save_m2m()  # Guardar relaciones ManyToMany si existieran

            return redirect("compra")  # Redirigir a la lista de compras

        return render(request, "compra/crear_compra.html", {"compra_form": compra_form, "formset": formset})