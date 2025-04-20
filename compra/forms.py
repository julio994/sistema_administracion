from django import forms
from .models import Compra, CompraInsumo
from django.forms import inlineformset_factory

class CompraForm(forms.ModelForm):
    class Meta:
        model = Compra
        fields = ['total', 'medio_pago']

    widgets = {
        'total': forms.NumberInput(attrs={'class': 'form-control'}),
        'medio_pago': forms.Select(attrs={'class': 'form-control'}),
    }

class CompraInsumoForm(forms.ModelForm):
    class Meta:
        model = CompraInsumo
        fields = ['insumo', 'cantidad', 'valor', 'medida']  # Incluir 'medida' aquí

    medida = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'readonly': 'readonly'}))

    class Media:
        js = ('admin/js/jquery.init.js', 'js/compra_detalle.js')  # Script JS para autocompletar

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'instance' in kwargs and kwargs['instance']:
            self.fields['medida'].initial = kwargs['instance'].insumo.medida.medida

CompraInsumoFormSet = inlineformset_factory(Compra, CompraInsumo, form=CompraInsumoForm, extra=10)