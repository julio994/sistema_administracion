from django import forms
from django.forms import modelformset_factory
from .models import Complemento, Subproducto

class ComplementoForm(forms.ModelForm):
    class Meta:
        model = Complemento
        fields = ['nombre']

class SubproductoForm(forms.ModelForm):
    class Meta:
        model = Subproducto
        fields = ['nombre', 'precio']

# Formset para Subproductos
SubproductoFormSet = modelformset_factory(Subproducto, form=SubproductoForm, extra=1, can_delete=True)
