# pedido/forms.py
from django import forms
from .models import Pedido, PedidoArticulo, Cliente
from django.contrib.auth.models import User
from django.forms import inlineformset_factory

class PedidoForm(forms.ModelForm):
    cliente = forms.ModelChoiceField(
        queryset=Cliente.objects.all(),
        empty_label="Seleccione un cliente",
        widget=forms.Select(attrs={"class": "border p-1 text-xs w-full"})
    )

    user = forms.ModelChoiceField(
        queryset=User.objects.all(),
        widget=forms.Select(attrs={"class": "border p-1 text-xs w-full"}),
        label="Usuario"
    )

    class Meta:
        model = Pedido
        fields = ['user', 'cliente', 'medio_pago', 'is_active','sub_total']
       
class PedidoArticuloForm(forms.ModelForm):
    class Meta:
        model = PedidoArticulo
        fields = ['pedido', 'articulo', 'subproducto', 'valor', 'cantidad', 'total']


PedidoArticuloFormSet = inlineformset_factory(
    Pedido, 
    PedidoArticulo, 
    form=PedidoArticuloForm,
    extra=3,  # Número de filas vacías adicionales
    max_num=None,  # No hay límite de artículos en un pedido
    can_delete=True  # Permitir eliminar artículos del pedido
)