from django import forms
from .models import Cliente

class ClienteForm(forms.Form):
    nombre = forms.CharField(max_length=100, label="Nombre")
    
    def save(self):
        Cliente.objects.create(
            nombre=self.cleaned_data['nombre']
        )