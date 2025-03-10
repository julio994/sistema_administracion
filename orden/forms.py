from django import forms
from .models import Orden, OrdenProducto
from django.forms import inlineformset_factory

class OrdenForm(forms.ModelForm):
    class Meta:
        model = Orden
        fields = ["user", "cliente", "is_active","medio_pago","sub_total"]  # `user` se asignará automáticamente en la vista

class OrdenProductoForm(forms.ModelForm):
    class Meta:
        model = OrdenProducto
        fields = ["producto","subproducto", "valor", "cantidad", "total"]

# Crear el Formset para OrdenProducto, vinculado a Orden
OrdenProductoFormSet = inlineformset_factory(
    Orden, 
    OrdenProducto, 
    form=OrdenProductoForm,
    extra=3,  # Número de filas vacías adicionales
    can_delete=True  # Permitir eliminar productos de la orden
)