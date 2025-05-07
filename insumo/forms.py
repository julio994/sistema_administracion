# forms.py
from django import forms
from .models import Insumo

class InsumoForm(forms.ModelForm):
    class Meta:
        model = Insumo
        fields = ['nombre', 'categoria_insumo', 'estacion', 'medida',
                  'cantidad_inicial', 'cantidad_compra', 'cantidad_venta', 'cantidad_total']

    def save(self, commit=True):
        insumo = super().save(commit=False)
        insumo.cantidad_total = (self.cleaned_data.get('cantidad_inicial') or 0) + \
                                (self.cleaned_data.get('cantidad_compra') or 0) - \
                                (self.cleaned_data.get('cantidad_venta') or 0)
        if commit:
            insumo.save()
        return insumo
