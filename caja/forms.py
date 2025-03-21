from django import forms
from medio.models import Medio
from .models import CajaDetalle, Caja

# Renombramos este formulario para evitar el conflicto
class CajaBaseForm(forms.Form):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Agregar un campo de base por cada medio de pago existente
        for medio in Medio.objects.all():
            self.fields[f'base_{medio.id}'] = forms.IntegerField(
                label=f'Base para {medio.nombre}', required=True, min_value=0
            )



class CajaForm(forms.ModelForm):
    class Meta:
        model = Caja
        fields = ["is_active"]
        widgets = {
            "is_active": forms.HiddenInput(),  # Ocultar el campo is_active
        }

class CajaDetalleForm(forms.ModelForm):
    class Meta:
        model = CajaDetalle
        fields = ["medio_pago", "base", "compra", "venta", "total"]
        widgets = {
            "medio_pago": forms.Select(attrs={"class": "form-control"}),
            "base": forms.NumberInput(attrs={"class": "form-control"}),
            "compra": forms.NumberInput(attrs={"class": "form-control"}),
            "venta": forms.NumberInput(attrs={"class": "form-control"}),
            "total": forms.NumberInput(attrs={"class": "form-control", "readonly": "readonly"}),
        }