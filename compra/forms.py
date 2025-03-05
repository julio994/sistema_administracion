from django import forms
from .models import Compra, CompraInsumo
from django.forms import inlineformset_factory

class CompraForm(forms.ModelForm):
    class Meta:
        model = Compra
        fields = ['total']  # Puedes agregar otros campos si los tienes

class CompraInsumoForm(forms.ModelForm):
    class Meta:
        model = CompraInsumo
        fields = ['insumo', 'medida', 'cantidad', 'valor']

# Crear un Formset para CompraInsumo relacionado con Compra
CompraInsumoFormSet = inlineformset_factory(
    Compra, CompraInsumo, 
    form=CompraInsumoForm,
    extra=1,  # Número de filas vacías adicionales en el formset
    can_delete=True  # Permitir eliminar insumos de la compra
)