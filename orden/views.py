from django.views.generic import DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.urls import reverse_lazy
from django.db.models import Sum
from django.views.generic import View
from django.contrib import messages
from django.forms import inlineformset_factory
from django.shortcuts import render, redirect
from .models import Orden,  OrdenProducto, Producto
from .forms import OrdenProductoForm, OrdenForm, OrdenProductoFormSet


class OrdenListView(ListView):
    model = Orden
    template_name = 'orden_list.html'
    context_object_name = 'lista_ordenes'  # Cambiar 'lista_ordenes' a 'ordenes'
    ordering = ['-order_date']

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
    

OrdenProductoFormSet = inlineformset_factory(
    Orden, OrdenProducto, form=OrdenProductoForm, extra=3, can_delete=True
)
class CreateOrdenView(LoginRequiredMixin, CreateView):
    template_name = "orden/crear_orden.html"
    success_url = reverse_lazy("lista_ordenes")

    def get(self, request, *args, **kwargs):
        form = OrdenForm(initial={"user": request.user})
        formset = OrdenProductoFormSet()
        productos = Producto.objects.all()  # Obtener los productos desde la BD
        return render(
            request, self.template_name, 
            {"form": form, "formset": formset, "productos": productos}
        )

    def post(self, request, *args, **kwargs):
        form = OrdenForm(request.POST)
        formset = OrdenProductoFormSet(request.POST)
        productos = Producto.objects.all()

        print("Datos enviados en request.POST:", request.POST)  # Debugging

        if not formset.is_valid():
            print("Errores en el formset:", formset.errors)

        if form.is_valid() and formset.is_valid():
            orden = form.save(commit=False)
            orden.user = request.user  
            orden.save()

            orden_productos = formset.save(commit=False)
            for orden_producto in orden_productos:
                orden_producto.orden = orden
                if orden_producto.valor and orden_producto.cantidad:
                    orden_producto.total = orden_producto.valor * orden_producto.cantidad
                orden_producto.save()

            messages.success(request, "Orden creada exitosamente.")
            return redirect(self.success_url)
        
        messages.error(request, "Hubo un error en el formulario.")
        return render(request, self.template_name, {"form": form, "formset": formset, "productos": productos})
    


class TotalPorMedioPagoView(ListView):
    template_name = "orden/total_por_medio_pago.html"
    context_object_name = "totales"

    def get_queryset(self):
        return (
            Orden.objects.values("medio_pago__nombre")
            .annotate(total=Sum("sub_total"))
            .order_by("medio_pago__nombre")
        )