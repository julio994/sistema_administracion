from django import forms
from django.forms import inlineformset_factory
from .models import Compra, CompraInsumo

class CompraForm(forms.ModelForm):
    class Meta:
        model = Compra
        fields = ['total', 'medio_pago']

class CompraInsumoForm(forms.ModelForm):
    medida = forms.CharField(required=False, disabled=True, label="Medida")
    class Meta:
        model = CompraInsumo
        fields = ['insumo', 'cantidad', 'valor']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if hasattr(self.instance, "insumo") and self.instance.insumo:
            self.fields['medida'].initial = getattr(self.instance.insumo.medida, "nombre", "")

# Formset para manejar múltiples insumos en una compra
CompraInsumoFormSet = inlineformset_factory(
    Compra, CompraInsumo, 
    form=CompraInsumoForm,
    extra=3,  # Número de filas vacías adicionales
    can_delete=True  # Permitir eliminar insumos de la compra
)