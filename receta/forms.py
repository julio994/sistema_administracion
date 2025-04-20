from django import forms
from django.forms import inlineformset_factory
from .models import Receta, RecetaDetalle

class RecetaForm(forms.ModelForm):
    class Meta:
        model = Receta
        fields = ['articulo']  

# FormSet para RecetaDetalle (detalles de la receta)
RecetaDetalleFormSet = inlineformset_factory(
    Receta,  # Modelo principal
    RecetaDetalle,  # Modelo relacionado
    form=forms.ModelForm,  # Usamos ModelForm para el formset
    fields=['insumo', 'medida', 'cantidad'],  # Campos del detalle
    extra=5,  # Número de formularios de detalle vacíos que se mostrarán
    can_delete=True  # Permitir eliminar detalles
)