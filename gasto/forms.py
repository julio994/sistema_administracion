from django import forms
from .models import CategoriaGasto, Gasto

class CategoriaGastoForm(forms.ModelForm):
    class Meta:
        model = CategoriaGasto
        fields = ['nombre', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre de la categoría'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descripción de la categoría',
                'rows': 3
            }),
        }


class GastoForm(forms.ModelForm):
    class Meta:
        model = Gasto
        fields = ['categoria', 'nombre_gasto', 'description', 'valor', 'medio_pago']
        widgets = {
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'nombre_gasto': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del gasto'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descripción del gasto',
                'rows': 3
            }),
            'valor': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Valor del gasto'
            }),
            'medio_pago': forms.Select(attrs={'class': 'form-select'}),
        }
