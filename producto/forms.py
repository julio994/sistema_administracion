from django import forms
from .models import Producto


class ProductoForm(forms.Form):
    nombre= forms.CharField(max_length=200, label="Nombre")    
    descripcion= forms.CharField(max_length=300, label="descripcion")
    precio=forms.DecimalField(max_digits=10, decimal_places=1, label="precio")
    disponibilidad= forms.BooleanField(initial=True, label="disponibilidad")
    foto= forms.ImageField(label="foto",required=False)
    

    def save(self):
        Producto.objects.create(
            nombre=self.cleaned_data['nombre'],   
            descripcion=self.cleaned_data['descripcion'], 
            precio=self.cleaned_data['precio'],
            disponibilidad=self.cleaned_data['disponibilidad'],
            foto=self.cleaned_data['foto'] ,

        )