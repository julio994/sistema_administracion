from django import forms
from .models import Medida

class MedidaForm(forms.Form):
    medida = forms.CharField(max_length=100, label='Medida' )
    descripcion = forms.CharField(max_length=200, label='Descripcion')


    def save(self):
        Medida.objects.create(
            medida=self.cleaned_data['medida'],
            descripcion=self.cleaned_data['descripcion'],


        )