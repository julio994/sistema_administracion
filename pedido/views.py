# pedido/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Pedido, PedidoArticulo
from .forms import PedidoForm, PedidoArticuloForm
from django.forms import inlineformset_factory
from articulo.models import Articulo
from django.views.generic import DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.urls import reverse_lazy
from django.db.models import Sum
from django.views.generic import View
from django.contrib import messages
from django.forms import inlineformset_factory
from django.shortcuts import render, redirect


def lista_pedidos(request):
    pedidos = Pedido.objects.all()
    return render(request, 'pedido/lista_pedidos.html', {'pedidos': pedidos})

def detalle_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    return render(request, 'pedido/detalle_pedido.html', {'pedido': pedido})

PedidoArticuloFormSet = inlineformset_factory(
    Pedido,
    PedidoArticulo,
    form=PedidoArticuloForm,
    extra=3,
    max_num=None,
    can_delete=True
)

class CreatePedidoView(LoginRequiredMixin, CreateView):
    template_name = "pedido/crear_pedido.html"
    success_url = reverse_lazy("lista_pedidos")

    def get(self, request, *args, **kwargs):
        form = PedidoForm(initial={"user": request.user})
        formset = PedidoArticuloFormSet()
        articulos = Articulo.objects.all()
        return render(
            request, self.template_name,
            {"form": form, "formset": formset, "articulos": articulos}
        )

    def post(self, request, *args, **kwargs):
        form = PedidoForm(request.POST)
        formset = PedidoArticuloFormSet(request.POST)
        articulos = Articulo.objects.all()

        if form.is_valid():
            pedido = form.save(commit=False)
            pedido.user = request.user
            pedido.save()

            valid_formset = []
            for form_articulo in formset:
                if form_articulo.has_changed():
                    if form_articulo.is_valid():
                        pedido_articulo = form_articulo.save(commit=False)
                        pedido_articulo.pedido = pedido
                        if pedido_articulo.valor and pedido_articulo.cantidad:
                            pedido_articulo.total = pedido_articulo.valor * pedido_articulo.cantidad
                        pedido_articulo.save()
                        valid_formset.append(pedido_articulo)
                    else:
                        print("Errores en un formulario de artículo:", form_articulo.errors)
                else:
                    print("Formulario de artículo vacío, omitiendo.")

            if valid_formset:
                pedido.calcular_subtotal() # Recalcular el subtotal antes de guardar el pedido
                messages.success(request, "Pedido creado exitosamente.")
                return redirect(self.success_url)
            else:
                messages.error(request, "No se agregaron artículos al pedido.")
                return render(request, self.template_name, {"form": form, "formset": formset, "articulos": articulos})
        else:
            messages.error(request, "Hubo un error en el formulario del pedido.")
            return render(request, self.template_name, {"form": form, "formset": formset, "articulos": articulos})

class TotalPorMedioPagoView(ListView):
    template_name = "orden/total_por_medio_pago.html"
    context_object_name = "totales"

    def get_queryset(self):
        return (
            Pedido.objects.values("medio_pago__nombre")
            .annotate(total=Sum("sub_total"))
            .order_by("medio_pago__nombre")
        )