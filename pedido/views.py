# pedido/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Pedido, PedidoArticulo
from .forms import PedidoForm, PedidoArticuloForm
from categoria_producto.models import Categoria_producto
from cliente.models import Cliente
from django.forms import inlineformset_factory
from django.http import JsonResponse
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
    extra=7,
    can_delete=True,
    validate_min=0
)

class CrearPedidoView(LoginRequiredMixin, CreateView):
    model = Pedido
    form_class = PedidoForm
    template_name = "pedido/crear_pedido.html"
    success_url = reverse_lazy("pedidos_activos")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Para el formset, si ya está en kwargs (cuando se reenvía con errores), úsalo; si no, crea uno nuevo
        if 'formset' not in kwargs:
            context['formset'] = PedidoArticuloFormSet()
        else:
            context['formset'] = kwargs['formset']

        # Datos adicionales para contexto
        pedidos_activos_info = Pedido.objects.filter(is_active=True).values('cliente_id', 'id')
        clientes_con_pedido_activo = {item['cliente_id']: item['id'] for item in pedidos_activos_info}

        context['categorias'] = Categoria_producto.objects.all()
        context['clientes'] = Cliente.objects.all()
        context['articulos'] = Articulo.objects.all()
        context['categoria_seleccionada'] = self.request.GET.get("categoria", None)
        context['clientes_con_pedido_activo'] = clientes_con_pedido_activo

        return context

    def get_initial(self):
        cliente_id = self.request.GET.get('cliente')
        initial_data = {'user': self.request.user}
        if cliente_id:
            try:
                cliente = Cliente.objects.get(pk=cliente_id)
                initial_data['cliente'] = cliente
            except Cliente.DoesNotExist:
                pass
        return initial_data

    def post(self, request, *args, **kwargs):
        form = PedidoForm(request.POST)
        formset = PedidoArticuloFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            self.object = form.save(commit=False)

            if "pagar" in request.POST:
                self.object.is_active = False
            else:
                self.object.is_active = True

            self.object.save()
            formset.instance = self.object
            formset.save()

            # Método para actualizar subtotal del pedido
            self.object.update_subtotal()

            if "crear" in request.POST:
                return redirect("pedidos_activos")
            return redirect(self.success_url)

        # Si hay errores en los formularios, los pasamos al contexto
        context = self.get_context_data(form=form, formset=formset)
        return render(request, self.template_name, context)
    
def editar_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    PedidoArticuloFormSet = inlineformset_factory(
        Pedido,
        PedidoArticulo,
        form=PedidoArticuloForm,
        extra=10,
        can_delete=True,
        validate_min=0
    )

    if request.method == 'POST':
        form = PedidoForm(request.POST, instance=pedido)
        formset = PedidoArticuloFormSet(request.POST, instance=pedido)
        if form.is_valid() and formset.is_valid():
            pedido = form.save(commit=False)
            if "pagar" in request.POST:
                pedido.is_active = False
            pedido.save()
            formset.save()
            pedido.update_subtotal()
            return redirect('lista_pedidos')
    else:
        form = PedidoForm(instance=pedido)
        formset = PedidoArticuloFormSet(instance=pedido)

    # Agregamos lógica para detectar clientes con pedidos activos
    pedidos_activos_info = Pedido.objects.filter(is_active=True).values('cliente_id', 'id')
    clientes_con_pedido_activo = {item['cliente_id']: item['id'] for item in pedidos_activos_info}

    categorias = Categoria_producto.objects.all()
    clientes = Cliente.objects.all()
    articulos = Articulo.objects.all()

    context = {
        'form': form,
        'formset': formset,
        'pedido_id': pk,
        'categorias': categorias,
        'articulos': articulos,
        'clientes': clientes,
        'clientes_con_pedido_activo': clientes_con_pedido_activo,  # 👈 clave
    }
    return render(request, 'pedido/crear_pedido.html', context)

def pedidos_activos(request):
    clientes = Cliente.objects.all()
    pedidos = Pedido.objects.filter(is_active=True)

    pedidos_activos_por_cliente = {}
    for pedido in pedidos:
        pedidos_activos_por_cliente[pedido.cliente_id] = pedido

    return render(request, 'pedido/pedidos_activos.html', {
        'clientes': clientes,
        'pedidos_activos_por_cliente': pedidos_activos_por_cliente
    })

def articulos_por_categoria(request, categoria_id):
    articulos = Articulo.objects.filter(categoria_producto_id=categoria_id)

    articulos_data = [
        {
            "id": articulo.id,
            "nombre": articulo.nombre,
            "precio": articulo.precio,
            "foto": articulo.foto.url if articulo.foto else "",
            "complemento": articulo.complemento.id if articulo.complemento else None,
            "subproductos": [
                {"id": sub.id, "nombre": sub.nombre, "precio": sub.precio}
                for sub in articulo.complemento.subproductos.all()
            ] if articulo.complemento else []
        }
        for articulo in articulos
    ]

    return JsonResponse({"productos": articulos_data})


class TotalPorMedioPagoView(ListView):
    template_name = "orden/total_por_medio_pago.html"
    context_object_name = "totales"

    def get_queryset(self):
        return (
            Pedido.objects.values("medio_pago__nombre")
            .annotate(total=Sum("sub_total"))
            .order_by("medio_pago__nombre")
        )
"""
    
PedidoArticuloFormSet = inlineformset_factory(
    Pedido, 
    PedidoArticulo, 
    form=PedidoArticuloForm,
    extra=8,
    max_num=None,
    can_delete=True,
    validate_min=0  # Cambiar validate_min a 0
)


class CreatePedidoView(LoginRequiredMixin, CreateView):
    model = Pedido
    form_class = PedidoForm
    template_name = "pedido/crear_pedido.html"
    success_url = reverse_lazy("lista_pedidos")

    def get(self, request, *args, **kwargs):
        form = PedidoForm(initial={"user": request.user})
        formset = PedidoArticuloFormSet()
        categorias = Categoria_producto.objects.all()
        clientes = Cliente.objects.all()

        categoria_id = request.GET.get("categoria", None)
        if categoria_id:
            categoria = get_object_or_404(Categoria_producto, id=categoria_id)
            articulos = Articulo.objects.filter(categoria_producto=categoria)
        else:
            articulos = Articulo.objects.all()

        return render(
            request, self.template_name,
            {
                "form": form,
                "formset": formset,
                "categorias": categorias,
                "articulos": articulos,
                "clientes": clientes,
                "categoria_seleccionada": categoria_id,
            }
        )

    def post(self, request, *args, **kwargs):
        form = PedidoForm(request.POST)
        formset = PedidoArticuloFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            pedido = form.save(commit=False)

            if "pagar" in request.POST:
                pedido.is_active = False  # Marcar como pagado/finalizado
            else:
                pedido.is_active = True  # Mantener activo (crear)

            pedido.save()
            formset.instance = pedido
            formset.save()
            pedido.update_subtotal()

            if "crear" in request.POST:
                return redirect("pedidos_activos")  # Reemplaza con tu URL
            return redirect(self.success_url)

        categorias = Categoria_producto.objects.all()
        clientes = Cliente.objects.all()
        articulos = Articulo.objects.all()

        return render(
            request, self.template_name,
            {
                "form": form,
                "formset": formset,
                "categorias": categorias,
                "articulos": articulos,
                "clientes": clientes,
            }
        )
    

def editar_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    PedidoArticuloFormSet = inlineformset_factory(
        Pedido,
        PedidoArticulo,
        form=PedidoArticuloForm,
        extra=10,
        can_delete=True,
        validate_min=0
    )
    if request.method == 'POST':
        form = PedidoForm(request.POST, instance=pedido)
        formset = PedidoArticuloFormSet(request.POST, instance=pedido)
        if form.is_valid() and formset.is_valid():
            pedido = form.save()
            formset.save()
            pedido.update_subtotal()
            return redirect('pedidos_activos')  # Redirigir a la lista de pedidos o donde desees
    else:
        form = PedidoForm(instance=pedido)
        formset = PedidoArticuloFormSet(instance=pedido)

    categorias = Categoria_producto.objects.all()
    clientes = Cliente.objects.all()
    articulos = Articulo.objects.all()

    return render(request, 'pedido/crear_pedido.html', {  # Reutilizamos el template de crear
        'form': form,
        'formset': formset,
        'pedido_id': pk,  # Para identificar que es una edición
        'categorias': categorias,
        'articulos': articulos,
        'clientes': clientes,
    })
"""