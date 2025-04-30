from django import forms
from django.forms import modelformset_factory
from .models import Adicional, ProductoAdicional

class AdicionalForm(forms.ModelForm):
    class Meta:
        model = Adicional 
        fields = ['nombre']

class ProductoAdicionalForm(forms.ModelForm):
    class Meta:
        model = ProductoAdicional
        fields = ['nombre', 'precio']

# Formset para Subproductos
ProductoAdicionalFormSet = modelformset_factory(ProductoAdicional, form=ProductoAdicionalForm, extra=1, can_delete=True)
