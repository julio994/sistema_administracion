from django import forms
from django.forms import inlineformset_factory
from .models import Producto, Subproducto
from django.forms import modelformset_factory

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'disponibilidad', 'foto']

class SubproductoForm(forms.ModelForm):
    class Meta:
        model = Subproducto
        fields = ['nombre', 'precio']

# Formset para agregar varios subproductos a un producto
SubproductoFormSet = modelformset_factory(Subproducto, form=SubproductoForm, extra=1, can_delete=True)
