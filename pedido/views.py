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

# Crear el Formset para PedidoArticulo, vinculado a Pedido
PedidoArticuloFormSet = inlineformset_factory(
    Pedido, 
    PedidoArticulo, 
    form=PedidoArticuloForm,
    extra=3,  # Número de filas vacías adicionales
    can_delete=True  # Permitir eliminar artículos del pedido
)

class CreatePedidoView(LoginRequiredMixin, CreateView):
    template_name = "pedido/crear_pedido.html"
    success_url = reverse_lazy("lista_pedidos")

    def get(self, request, *args, **kwargs):
        form = PedidoForm(initial={"user": request.user})
        formset = PedidoArticuloFormSet()
        articulos = Articulo.objects.all()  # Obtener los artículos desde la BD
        return render(
            request, self.template_name, 
            {"form": form, "formset": formset, "articulos": articulos}
        )

    def post(self, request, *args, **kwargs):
        form = PedidoForm(request.POST)
        formset = PedidoArticuloFormSet(request.POST)
        articulos = Articulo.objects.all()

        print("Datos enviados en request.POST:", request.POST)  # Debugging

        if not formset.is_valid():
            print("Errores en el formset:", formset.errors)

        if form.is_valid() and formset.is_valid():
            pedido = form.save(commit=False)
            pedido.user = request.user  
            pedido.save()

            pedido_articulos = formset.save(commit=False)
            for pedido_articulo in pedido_articulos:
                pedido_articulo.pedido = pedido
                if pedido_articulo.valor and pedido_articulo.cantidad:
                    pedido_articulo.total = pedido_articulo.valor * pedido_articulo.cantidad
                pedido_articulo.save()

            messages.success(request, "Pedido creado exitosamente.")
            return redirect(self.success_url)
        
        messages.error(request, "Hubo un error en el formulario.")
        return render(request, self.template_name, {"form": form, "formset": formset, "articulos": articulos})
