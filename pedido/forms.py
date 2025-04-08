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

    # Si tienes un modelo de Mesa y el Pedido tiene una ForeignKey a Mesa:
    # mesa = forms.ModelChoiceField(
    #     queryset=Mesa.objects.all(),
    #     empty_label="Seleccione una mesa",
    #     widget=forms.Select(attrs={"class": "border p-1 text-xs w-full"}),
    #     required=False  # O True, dependiendo de tu lógica
    # )

    class Meta:
        model = Pedido
        fields = ['user', 'cliente', 'medio_pago', 'is_active','sub_total' #, 'mesa' si agregaste el campo
                  ]

class PedidoArticuloForm(forms.ModelForm):
    class Meta:
        model = PedidoArticulo
        fields = ['pedido', 'articulo', 'subproducto', 'valor', 'cantidad', 'total']

PedidoArticuloFormSet = inlineformset_factory(
    Pedido,
    PedidoArticulo,
    form=PedidoArticuloForm,
    extra=3,
    max_num=None,
    can_delete=True,
    validate_min=0
)