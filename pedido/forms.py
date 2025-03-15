# pedido/forms.py
from django import forms
from .models import Pedido, PedidoArticulo
from django.forms import inlineformset_factory

class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['user', 'cliente', 'medio_pago', 'is_active','sub_total']

class PedidoArticuloForm(forms.ModelForm):
    class Meta:
        model = PedidoArticulo
        fields = ['pedido', 'articulo', 'subproducto', 'valor', 'cantidad', 'total']


# Crear el Formset para OrdenProducto, vinculado a Orden
OrdenProductoFormSet = inlineformset_factory(
    Pedido, 
    PedidoArticulo, 
    form=PedidoArticuloForm,
    extra=3,  # Número de filas vacías adicionales
    can_delete=True  # Permitir eliminar productos de la orden
)