from django import forms
from .models import Pedido, PedidoArticulo, Cliente, Subproducto, Medio, Articulo, ProductoAdicional
from django.contrib.auth.models import User
from django.forms import inlineformset_factory

class PedidoForm(forms.ModelForm):
    cliente = forms.ModelChoiceField(
        queryset=Cliente.objects.all(),
        empty_label=None,  # Cambia "Seleccione un cliente" a None
        widget=forms.Select(attrs={"class": "border p-1 text-xs w-full"})
    )

    user = forms.ModelChoiceField(
        queryset=User.objects.all(),
        widget=forms.Select(attrs={"class": "border p-1 text-xs w-full"}),
        label="Usuario",
        empty_label=None,  # Agrega empty_label=None aquí
    )

    medio_pago = forms.ModelChoiceField(
        queryset=Medio.objects.all(),
        empty_label=None,
        widget=forms.Select(attrs={"class": "border p-1 text-xs w-full"})
    )

    class Meta:
        model = Pedido
        fields = ['user', 'cliente', 'medio_pago', 'is_active', 'sub_total']

class PedidoArticuloForm(forms.ModelForm):
    articulo = forms.ModelChoiceField(
        queryset=Articulo.objects.all(),
        widget=forms.Select(attrs={"class": "border p-1 text-xs w-full"}),
        empty_label='',  # Agrega empty_label=None aquí
    )
    subproducto = forms.ModelChoiceField(
        queryset=Subproducto.objects.all(),
        widget=forms.Select(attrs={"class": "border p-1 text-xs w-full"}),
        required=False,
        empty_label='',  # Agrega empty_label=None aquí
    )
    adicional = forms.ModelChoiceField(  # Nuevo campo para Adicional
        queryset=ProductoAdicional.objects.all(),
        widget=forms.Select(attrs={"class": "border p-1 text-xs w-full"}),
        required=False,
        empty_label='',
        label='Adicional'
    )

    class Meta:
        model = PedidoArticulo
        fields = ['pedido', 'articulo', 'subproducto', 'adicional', 'valor', 'cantidad', 'total']  # Agrega 'adicional' aquí
        widgets = {
            'pedido': forms.HiddenInput(),
        }
        css_class = 'pedido-articulo-form' # Añadimos esta clase para identificar las filas

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['subproducto'].label_from_instance = lambda obj: obj.insumo.nombre


PedidoArticuloFormSet = inlineformset_factory(
    Pedido,
    PedidoArticulo,
    form=PedidoArticuloForm,
    extra=7,
    max_num=None,
    can_delete=True,
    validate_min=0
)