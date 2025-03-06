from django.views.generic import DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import View
from django.shortcuts import render, redirect
from producto.models import Producto
from .models import Orden,  OrdenProducto
from .forms import OrdenProductoForm, OrdenForm, OrdenProductoFormSet


class MyOrderView(LoginRequiredMixin, DetailView):
    model = Orden
    template_name = "orden/orden.html"
    context_object_name = "orden"

    def get_object(self, queryset=None):
        return Orden.objects.filter(is_active=True, user=self.request.user).first()


class CreateOrdenProductoView(LoginRequiredMixin, CreateView):
    template_name = "orden/crear_orden.html"
    form_class = OrdenProductoForm
    success_url = reverse_lazy("orden")

    def form_valid(self, form):
        orden, _ = Orden.objects.get_or_create(
            is_active=True,
            user=self.request.user,
        )
        form.instance.orden = orden
        form.instance.quantity = 1
        form.save()
        return super().form_valid(form)
    


class CreateOrdenView(LoginRequiredMixin, CreateView):
    template_name = "orden/crear_orden.html"
    success_url = reverse_lazy("orden")

    def get(self, request, *args, **kwargs):
        form = OrdenForm(initial={"user": request.user})
        formset = OrdenProductoFormSet()
        return render(request, self.template_name, {"form": form, "formset": formset})

    def post(self, request, *args, **kwargs):
        form = OrdenForm(request.POST)
        formset = OrdenProductoFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            orden = form.save(commit=False)
            orden.user = request.user  # Asigna el usuario actual
            orden.save()

            orden_productos = formset.save(commit=False)
            for orden_producto in orden_productos:
                orden_producto.orden = orden
                # Calcular el total automáticamente
                if orden_producto.valor and orden_producto.cantidad:
                    orden_producto.total = orden_producto.valor * orden_producto.cantidad
                orden_producto.save()

            return redirect(self.success_url)

        return render(request, self.template_name, {"form": form, "formset": formset})