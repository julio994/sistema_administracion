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
    medio_pago = forms.ModelChoiceField(queryset=Medio.objects.all(), label="Medio de Pago")
    base = forms.DecimalField(max_digits=10, decimal_places=2, label="Base de dinero")
    
    class Meta:
        model = CajaBase
        fields = ['medio_pago', 'base']

# FormSet para manejar múltiples bases de medios de pago
CajaBaseFormSet = inlineformset_factory(Caja, CajaBase, form=CajaBaseForm, extra=Medio.objects.count())
