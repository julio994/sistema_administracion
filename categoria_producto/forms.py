from django import forms
from .models import Categoria_producto

class CategoriaProductoForm(forms.ModelForm):
    class Meta:
        model = Categoria_producto
        fields = ['name', 'description']
        labels = {
            'name': 'Nombre',
            'description': 'Descripción',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
        }