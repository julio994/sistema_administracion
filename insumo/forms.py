# forms.py
from django import forms
from .models import Insumo

# forms.py
class InsumoForm(forms.ModelForm):
    class Meta:
        model = Insumo
        fields = ['establecimiento', 'nombre', 'categoria_insumo', 'estacion', 'medida',
                  'cantidad_inicial', 'cantidad_compra', 'cantidad_venta', 'cantidad_total']
        
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'categoria_insumo': forms.Select(attrs={'class': 'form-select'}),
            'cantidad_inicial': forms.NumberInput(attrs={'class': 'form-control'}),
        }

    def save(self, commit=True):
        insumo = super().save(commit=False)
        insumo.cantidad_total = (self.cleaned_data.get('cantidad_inicial') or 0) + \
                                (self.cleaned_data.get('cantidad_compra') or 0) - \
                                (self.cleaned_data.get('cantidad_venta') or 0)
        if commit:
            insumo.save()
        return insumo
