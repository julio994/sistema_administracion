from django import forms
from .models import Estacion

class EstacionForm(forms.Form):
    nombre = forms.CharField(max_length=100, label="Nombre")
    descripcion = forms.CharField(max_length=200, label="Descripcion")


    def save(self):
        Estacion.objects.create(
            nombre=self.cleaned_data['nombre'],
            descripcion=self.cleaned_data['descripcion'],


        )