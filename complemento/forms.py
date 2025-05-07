from django import forms
from django.forms import inlineformset_factory
from .models import Complemento, Subproducto

class ComplementoForm(forms.ModelForm):
    class Meta:
        model = Complemento
        fields = ['nombre']

class SubproductoForm(forms.ModelForm):
    class Meta:
        model = Subproducto
        fields = ['insumo', 'precio']

SubproductoFormSet = inlineformset_factory(
    Complemento,
    Subproducto,
    form=SubproductoForm,
    extra=1,
    can_delete=True
)
