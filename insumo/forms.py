from django import forms
from .models import Insumo, Estacion, Medida


class InsumoForm(forms.Form):
    nombre = forms.CharField(max_length=100 ,label='Nombre')
    estacion = forms.ModelChoiceField(queryset=Estacion.objects.all(), label="Estación")
    medida = forms.ModelChoiceField(queryset=Medida.objects.all(), label="Medida")
    cantidad_inicial = forms.IntegerField(initial=0, label='Cantidad inicial')
    cantidad_compra = forms.IntegerField(initial=0, label='Cantidad compra')
    cantidad_venta = forms.IntegerField(initial=0, label='Cantidad venta')
    cantidad_total = forms.IntegerField(initial=0,  label='total' )
    

    def save(self):
        Insumo.objects.create(

            nombre = self.cleaned_data['nombre'],
            estacion = self.cleaned_data['estacion'],
            medida =self.cleaned_data['medida'], 
            cantidad_inicial = self.cleaned_data['cantidad_inicial'],
            cantidad_compra =self.cleaned_data['cantidad_compra'],
            cantidad_venta = self.cleaned_data['cantidad_venta'],
            cantidad_total = self.cleaned_data['cantidad_total'],

        )