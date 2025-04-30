# forms.py
from django import forms
from .models import Articulo

class ArticuloForm(forms.ModelForm):
    class Meta:
        model = Articulo
        fields = [
            'nombre', 
            'categoria_producto',
            'descripcion', 
            'precio', 
            'disponibilidad', 
            'foto', 
            'complemento',
            'adicional',  # <-- campo añadido
        ]