# pedido/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Pedido, PedidoArticulo
from .forms import PedidoForm, PedidoArticuloForm
from categoria_producto.models import Categoria_producto
from cliente.models import Cliente
from adicional.models import Adicional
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
from django.http import Http404
from establecimiento.mixins import obtener_establecimiento_desde_sesion





class PedidoListView(ListView):
    model = Pedido
    template_name = 'pedido/lista_pedidos.html'
    context_object_name = 'pedidos'  # Para que en el HTML uses {{ pedidos }}

    def get_queryset(self):
        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        return Pedido.objects.filter(establecimiento=establecimiento)

    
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
        pedidos_activos_info = Pedido.objects.filter(is_active=True).values('cliente_id', 'id')
        clientes_con_pedido_activo = {item['cliente_id']: item['id'] for item in pedidos_activos_info}

        context['formset'] = PedidoArticuloFormSet()
        context['categorias'] = Categoria_producto.objects.all()
        # ✅ No necesitamos filtrar clientes aquí, el formulario lo hará
        context['clientes'] = Cliente.objects.all()
        context['categoria_seleccionada'] = self.request.GET.get("categoria", None)
        context['clientes_con_pedido_activo'] = clientes_con_pedido_activo

        establecimiento = obtener_establecimiento_desde_sesion(self.request)
        context['articulos'] = Articulo.objects.filter(establecimiento=establecimiento)

        return context

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        # eliminar esta línea si no usas request en el formulario
        # kwargs['request'] = self.request
        return kwargs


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
        form = self.get_form()
        formset = PedidoArticuloFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            self.object = form.save(commit=False)
            try:
                establecimiento = obtener_establecimiento_desde_sesion(request)
                self.object.establecimiento = establecimiento
            except Http404:
                messages.error(request, "Establecimiento no válido o no seleccionado.")
                return redirect("lista_pedidos")

            if "pagar" in request.POST:
                self.object.is_active = False
            else:
                self.object.is_active = True

            self.object.save()
            formset.instance = self.object
            formset.save()
            self.object.update_subtotal()

            if "crear" in request.POST:
                return redirect("pedidos_activos")
            return redirect(self.success_url)
        else:
            self.object = None
            context = self.get_context_data()
            context['form'] = form
            context['formset'] = formset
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
        # ✅ Pasar la request al instanciar el formulario
        form = PedidoForm(request.POST, instance=pedido, request=request)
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
        # ✅ Pasar la request al instanciar el formulario
        form = PedidoForm(instance=pedido, request=request)
        formset = PedidoArticuloFormSet(instance=pedido)

    establecimiento = obtener_establecimiento_desde_sesion(request)
    articulos = Articulo.objects.filter(establecimiento=establecimiento)
    pedidos_activos_info = Pedido.objects.filter(is_active=True).values('cliente_id', 'id')
    clientes_con_pedido_activo = {item['cliente_id']: item['id'] for item in pedidos_activos_info}
    categorias = Categoria_producto.objects.all()
    # ✅ No necesitamos filtrar clientes aquí, el formulario lo hará
    clientes = Cliente.objects.all()

    context = {
        'form': form,
        'formset': formset,
        'pedido_id': pk,
        'categorias': categorias,
        'articulos': articulos,
        'clientes': clientes,
        'clientes_con_pedido_activo': clientes_con_pedido_activo,
    }
    return render(request, 'pedido/crear_pedido.html', context)
def pedidos_activos(request):
    establecimiento = obtener_establecimiento_desde_sesion(request)

    # ✅ Filtrar los clientes por el establecimiento obtenido del mixin
    clientes = Cliente.objects.filter(establecimiento=establecimiento)

    pedidos = Pedido.objects.filter(is_active=True, establecimiento=establecimiento)
    pedidos_activos_por_cliente = {}
    for pedido in pedidos:
        pedidos_activos_por_cliente[pedido.cliente_id] = pedido

    return render(request, 'pedido/pedidos_activos.html', {
        'clientes': clientes,
        'pedidos_activos_por_cliente': pedidos_activos_por_cliente
    })

def articulos_por_categoria(request, categoria_id):
    # ✅ Obtener establecimiento desde sesión
    establecimiento = obtener_establecimiento_desde_sesion(request)

    # ✅ Filtrar artículos por categoría y establecimiento
    articulos = Articulo.objects.filter(
        categoria_producto_id=categoria_id,
        establecimiento=establecimiento
    )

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
    template_name = "pedido/total_medio_pago.html"
    context_object_name = "totales"

    def get_queryset(self):
        # ✅ Obtener el establecimiento desde la sesión utilizando el mixin
        establecimiento = obtener_establecimiento_desde_sesion(self.request)

        # ✅ Filtrar los pedidos por el establecimiento obtenido
        return (
            Pedido.objects.filter(establecimiento=establecimiento)
            .values("medio_pago__nombre")
            .annotate(total=Sum("sub_total"))
            .order_by("medio_pago__nombre")
        )