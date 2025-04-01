from django import forms
from .models import Caja, CajaBase
from medio.models import Medio
from django.forms import inlineformset_factory

class AbrirCajaForm(forms.ModelForm):
    class Meta:
        model = Caja
        fields = []  # No necesitamos campos específicos, solo abrir la caja

class CerrarCajaForm(forms.ModelForm):
    class Meta:
        model = Caja
        fields = []  # Solo se usa para cerrar la caja

class CajaBaseForm(forms.ModelForm):
    class Meta:
        model = CajaBase
        fields = ['medio_pago', 'base']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filtra los medios de pago para mostrar solo "efectivo"
        self.fields['medio_pago'].queryset = Medio.objects.filter(nombre='efectivo')

CajaBaseFormSet = inlineformset_factory(Caja, CajaBase, form=CajaBaseForm, extra=1, can_delete=False)