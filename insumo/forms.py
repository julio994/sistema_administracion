from django import forms
from .models import Insumo, Estacion, Medida, Categoria_insumo


class InsumoForm(forms.Form):
    nombre = forms.CharField(max_length=100 ,label='Nombre')
    categoria_insumo = forms.ModelChoiceField(queryset=Categoria_insumo.objects.all(), label="Categoria")
    estacion = forms.ModelChoiceField(queryset=Estacion.objects.all(), label="Estación")
    medida = forms.ModelChoiceField(queryset=Medida.objects.all(), label="Medida")
    cantidad_inicial = forms.IntegerField(initial=0, label='Cantidad inicial')
    cantidad_compra = forms.IntegerField(initial=0, label='Cantidad compra')
    cantidad_venta = forms.IntegerField(initial=0, label='Cantidad venta')
    cantidad_total = forms.IntegerField(initial=0,  label='total' )
    

    def save(self):
        cantidad_inicial = self.cleaned_data['cantidad_inicial']
        cantidad_compra = self.cleaned_data['cantidad_compra']
        cantidad_venta = self.cleaned_data['cantidad_venta']
        
        cantidad_total = (cantidad_inicial or 0) + (cantidad_compra or 0) - (cantidad_venta or 0)

        Insumo.objects.create(
            nombre=self.cleaned_data['nombre'],
            categoria_insumo=self.cleaned_data['categoria_insumo'],
            estacion=self.cleaned_data['estacion'],
            medida=self.cleaned_data['medida'],
            cantidad_inicial=cantidad_inicial,
            cantidad_compra=cantidad_compra,
            cantidad_venta=cantidad_venta,
            cantidad_total=cantidad_total,
        )